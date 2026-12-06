"""Educational rigid transformations for a stationary tabletop robot.
Convention: T_AB maps B coordinates into A; column vectors; radians.
"""
import numpy as np


def skew(v):
    x, y, z = np.asarray(v, dtype=float)
    return np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def exp_so3(phi):
    """Rotation vector (axis times angle) to rotation matrix."""
    phi = np.asarray(phi, dtype=float)
    theta = np.linalg.norm(phi)
    K = skew(phi)
    a = np.sinc(theta / np.pi)
    b = 0.5 * np.sinc(theta / (2 * np.pi)) ** 2
    return np.eye(3) + a * K + b * (K @ K)


def pose(R, t):
    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = t
    return T


def inverse(T):
    R, t = T[:3, :3], T[:3, 3]
    return pose(R.T, -R.T @ t)


def transform_point(T, p):
    return T[:3, :3] @ np.asarray(p) + T[:3, 3]


def test():
    from scipy.spatial.transform import Rotation
    rng = np.random.default_rng(20261206)
    worst = np.zeros(5)
    for phi in np.vstack([np.zeros(3), [1e-12, 0, 0], [np.pi, 0, 0], rng.normal(size=(1000, 3))]):
        R = exp_so3(phi)
        T = pose(R, rng.normal(size=3))
        U = pose(exp_so3(rng.normal(size=3)), rng.normal(size=3))
        p = rng.normal(size=3)
        errors = [np.max(np.abs(R.T @ R - np.eye(3))), abs(np.linalg.det(R)-1),
                  np.max(np.abs(R-Rotation.from_rotvec(phi).as_matrix())),
                  np.max(np.abs(transform_point(inverse(T), transform_point(T, p))-p)),
                  np.max(np.abs(transform_point(T @ U, p)-transform_point(T, transform_point(U, p))))]
        worst = np.maximum(worst, errors)
    assert np.all(worst < 1e-12), worst
    T_WB = pose(exp_so3([0, 0, np.pi/2]), [2, 1, 0])
    T_BC = pose(np.eye(3), [0.3, 0, 0.2])
    p_W = transform_point(T_WB @ T_BC, [0.5, 0.1, 0])
    np.testing.assert_allclose(p_W, [1.9, 1.8, 0.2], atol=1e-12)
    for name, err in zip(['orthogonality','determinant','SciPy agreement','inverse round trip','composition'], worst):
        print(f'{name}: {err:.3e}')
    print('PASS: 1003 rotation cases, five checks each, plus tabletop example')
    print('Tabletop point in world:', p_W)


if __name__ == '__main__':
    test()

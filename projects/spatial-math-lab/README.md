# Spatial mathematics lab — Lesson 01

Educational experiment for a stationary tabletop robot and camera. No hardware or company data is used.

## Conventions
Column vectors; right-handed frames; radians; T_AB maps coordinates in frame B to frame A. Rotation matrices are proper orthogonal matrices. A point transforms as p_A = R_AB p_B + t_AB, while a free vector transforms without translation. Composition is T_AC = T_AB T_BC.

## Derivation
A rotation vector phi is an axis times its angle theta. With K = skew(phi), Rodrigues' formula is R = I + (sin(theta)/theta) K + ((1-cos(theta))/theta^2) K^2. The implementation evaluates these coefficients with normalized sinc, including the limit at zero. A homogeneous transform has blocks R, t, 0, 1. Its inverse has blocks R^T, -R^T t, 0, 1.

## Run
From this directory:

    python -m pip install numpy scipy
    python spatial_lab.py

SciPy is used as an independent reference implementation in the test, not to implement the rotation itself.

## Results
Local execution on 2026-12-06: 1,003 rotation vectors (1,000 seeded random vectors plus zero, near zero and pi), five checks per vector, and one known tabletop transform example. All checks passed at absolute tolerance 1e-12. Maximum absolute errors:
- Orthogonality: 2.331e-15
- Determinant: 2.331e-15
- Agreement with SciPy: 1.332e-15
- Inverse round trip: 7.105e-15
- Composition: 8.882e-16

Tabletop example: base position (2,1,0) m, base orientation 90 degrees about z, camera offset (0.3,0,0.2) m and aligned axes, observed point (0.5,0.1,0) m in camera frame. World point (1.9,1.8,0.2) m.

## Limits
Ideal exact transforms; no calibration noise, timestamp uncertainty, input validation for malformed matrices, hardware tests or runtime benchmarks. Educational code, not a production library.

## Further reading
- Modern Robotics, Chapter 3: https://modernrobotics.northwestern.edu/chapters/chapter3/
- SciPy Rotation documentation: https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.html

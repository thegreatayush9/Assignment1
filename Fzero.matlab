% MATLAB Assignment 1 - Part (d): Built-in Function 'fzero'
clc; clear;

% 1. Constants and Operating Conditions
R = 0.08206;                % L atm / (mol K) [cite: 11]
Tc = 407.5;                 % K [cite: 11]
Pc = 111.3;                 % atm [cite: 11]
T = 250 + 273.15;           % Convert 250°C to Kelvin (523.15 K) [cite: 6]
P = 10;                     % atm [cite: 6]

% 2. Calculate EOS Constants
% Van der Waals Constants [cite: 9, 10]
a_vdw = (27 * R^2 * Tc^2) / (64 * Pc);
b_vdw = (R * Tc) / (8 * Pc);

% Redlich-Kwong Constants [cite: 6]
a_rk = (0.42748 * R^2 * Tc^2.5) / Pc;
b_rk = (0.08664 * R * Tc) / Pc;

% 3. Define Anonymous Functions f(v) = 0
f_vdw = @(v) (P + a_vdw/v^2)*(v - b_vdw) - R*T;
f_rk = @(v) P - (R*T)/(v - b_rk) + a_rk/(sqrt(T) * v * (v + b_rk));

% 4. Initial Guess (Ideal Gas Law)
v_ideal = R * T / P;

% 5. Solve using fzero with Timing 
% Van der Waals Solution
tic;
[v_vdw_res, ~, ~, output_vdw] = fzero(f_vdw, v_ideal);
time_vdw = toc;

% Redlich-Kwong Solution
tic;
[v_rk_res, ~, ~, output_rk] = fzero(f_rk, v_ideal);
time_rk = toc;

% 6. Display Results in Comparison Format 
fprintf('--- Comparison of Built-in fzero Results ---\n');
fprintf('EOS Method\t\t Volume (v)\t Time (sec)\t Function evals\n');
fprintf('------------------------------------------------------------\n');
fprintf('Van der Waals\t %.5f\t\t %.8f\t %d\n', v_vdw_res, time_vdw, output_vdw.funcCount);
fprintf('Redlich-Kwong\t %.5f\t\t %.8f\t %d\n', v_rk_res, time_rk, output_rk.funcCount);
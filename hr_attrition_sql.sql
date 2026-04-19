CREATE DATABASE hr_attrition_db;
USE hr_attrition_db;
SELECT * FROM employee_attrition;
#Total Employees
SELECT COUNT(*) AS total_employees
FROM employee_attrition;
#Attrition count
SELECT Attrition, COUNT(*) AS employee_count
FROM employee_attrition
GROUP BY Attrition;
#Department wise attrition 
SELECT Department, Attrition, COUNT(*) AS total
FROM employee_attrition
GROUP BY Department, Attrition
ORDER BY total DESC;
#Average Monthly Income by Department
SELECT Department, AVG(MonthlyIncome) AS avg_salary
FROM employee_attrition
GROUP BY Department
ORDER BY avg_salary DESC;
#Overtime vs Attrition
SELECT OverTime,
Attrition,
COUNT(*) AS total
FROM employee_attrition
GROUP BY OverTime, Attrition
ORDER BY total DESC;
#Job Role-wise Attrition
SELECT JobRole,
Attrition,
COUNT(*) AS total
FROM employee_attrition
GROUP BY JobRole, Attrition
ORDER BY total DESC;
#Average Experience of Employees
SELECT AVG(TotalWorkingYears) AS avg_experience
FROM employee_attrition;
#Distance from Home Impact
SELECT DistanceFromHome,
COUNT(*) AS total_employees
FROM employee_attrition
GROUP BY DistanceFromHome
ORDER BY total_employees DESC;
#High Salary Employees
SELECT * FROM employee_attrition
WHERE MonthlyIncome > 10000
ORDER BY MonthlyIncome DESC;
#Employees with more than 10years Experience
SELECT * FROM employee_attrition
WHERE TotalWorkingYears > 10
ORDER BY TotalWorkingYears DESC;
#Employees Working Overtime and left Company
SELECT * FROM employee_attrition
WHERE OverTime = 'Yes'
AND Attrition = 'Yes';
#Top Risk Employees
SELECT 'ï»¿Age',
Department,
JobRole,
MonthlyIncome,
OverTime, 
DistanceFromHome,
Attrition
FROM employee_attrition
WHERE Attrition = 'Yes'
ORDER BY MonthlyIncome ASC;

DESC employee_attrition;


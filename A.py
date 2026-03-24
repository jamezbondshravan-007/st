


"""

### **Section A: Answer Key**

1.  **What is a string in Python?**
    A string is an **immutable sequence of characters** used to represent text. In Python, strings are created by enclosing characters inside single (`' '`), double (`" "`), or triple quotes (`''' '''`).

2.  **What are list operations?**
    List operations are actions performed to manipulate list data. Common examples include:
    * **Concatenation:** Joining two lists using `+`.
    * **Repetition:** Repeating a list using `*`.
    * **Membership:** Checking if an item exists using `in`.
    * **Slicing:** Accessing a specific range of elements.

3.  **Differentiate between for loop and while loop.**
    * **For loop:** Used for iterating over a sequence (like a list, tuple, or range) where the number of iterations is usually **fixed or known**.
    * **While loop:** Continues to execute as long as a specified **boolean condition** remains `True`. It is used when the number of iterations is not known beforehand.

4.  **What is PIP in Python?**
    PIP stands for **"Preferred Installer Program."** It is the standard package manager for Python, used to install, update, and manage additional libraries and dependencies (like Pandas or NumPy) from the Python Package Index (PyPI).

5.  **Define a DataFrame in Pandas.**
    A DataFrame is a **two-dimensional, size-mutable, and tabular** data structure. It organizes data into rows and columns, similar to a spreadsheet or a SQL table, making it essential for data analysis and manipulation.

6.  **What is the purpose of a histogram?**
    The primary purpose of a histogram is to visualize the **underlying frequency distribution** of a continuous numerical dataset. it helps identify the shape of the data, its center, and its spread (variance).
    
7.  **What is ordinal data?**
    Ordinal data is a type of categorical data where the categories have a **natural, logical order or ranking**, but the mathematical distance between the values is unknown. 
    *Example: Ranking satisfaction as "Poor," "Average," and "Excellent."*

8.  **What is skewness?**
    Skewness is a statistical measure that describes the **asymmetry of a probability distribution** around its mean. 
    * **Positive Skew:** Tail is longer on the right.
    * **Negative Skew:** Tail is longer on the left.
    
9.  **Differentiate between population and sample.**
    * **Population:** Refers to the **entire group** of individuals or objects that you want to draw conclusions about (e.g., all students in a university).
    * **Sample:** A **subset or smaller group** selected from the population that is used to represent the whole in an analysis.

10. **What decision is made if p-value < level of significance?**
    If the $p\text{-value}$ is less than the level of significance (usually $\alpha = 0.05$), the decision is to **reject the null hypothesis ($H_0$)**. This indicates that the observed results are statistically significant and unlikely to have occurred by chance.

"""









"""set-b"""



"""



# SECTION-A: Short Answers (10×2=20)

**1. Comparison (Relational) Operators:**
Operators used to compare two values, returning `True` or `False`. Examples: `==`, `!=`, `>`, `<`, `>=`, `<=`.

**2. List vs Tuple:**
| List | Tuple |
|------|-------|
| Mutable (can change) | Immutable (cannot change) |
| `[1, 2, 3]` | `(1, 2, 3)` |
| Slower | Faster |

**3. Syntax for defining a function:**
```python
def function_name(parameters):
    # body
    return value
```

**4. Use of `break` statement:**
Terminates the loop immediately when a condition is met, transferring control to the statement after the loop.

**5. `loc` vs `iloc` in Pandas:**
- `loc` — label-based indexing (uses row/column names)
- `iloc` — integer position-based indexing (uses index numbers)

**6. When to use a Bar Plot:**
When comparing categorical data or showing frequency/count of discrete categories (e.g., number of students per grade).

**7. Median:**
The middle value of a sorted dataset. If even number of values, it's the average of the two middle values.

**8. Kurtosis:**
A measure of the "tailedness" of a distribution. High kurtosis = heavy tails; low kurtosis = light tails. Normal distribution kurtosis = 3.

**9. Paired Sample t-test:**
Used when comparing two related groups (same subjects measured twice), e.g., before and after a treatment on the same individuals.

**10. Decision when p-value > level of significance:**
**Fail to reject the null hypothesis (H₀)** — there is insufficient evidence to support the alternative hypothesis.

---

# SECTION-B: Answers

## Question 1 — Python Programs

### a) String: Length and Reverse
```python
s = input("Enter a string: ")
print("Length:", len(s))
print("Reverse:", s[::-1])
```

### b) List of 8 elements — Add, Remove, Display
```python
my_list = [10, "hello", 3.14, True, 99, "world", 0, [1,2]]
my_list.append("new_element")       # Add
my_list.remove(99)                  # Remove
print("Updated List:", my_list)
```

### c) Set from list — Add element, No duplicates
```python
my_list = [10, "hello", 3.14, True, 10, "hello"]  # has duplicates
my_set = set(my_list)
print("Set (duplicates removed):", my_set)
my_set.add("new_item")
my_set.add("hello")   # duplicate - won't be added
print("After adding elements:", my_set)
```

### d) Dictionary — Students scoring > 75
```python
students = {"Alice": 85, "Bob": 70, "Charlie": 92}
print("Students with marks > 75:")
for name, marks in students.items():
    if marks > 75:
        print(name, "-", marks)
```

### e) Identity and Bitwise Operators
```python
# Identity Operators
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print("b is a:", b is a)       # True (same object)
print("c is a:", c is a)       # False (different object)
print("c is not a:", c is not a)  # True

# Bitwise Operators
x, y = 12, 10   # 1100, 1010 in binary
print("AND:", x & y)    # 8  (1000)
print("OR:", x | y)     # 14 (1110)
print("XOR:", x ^ y)    # 6  (0110)
print("NOT x:", ~x)     # -13
print("Left Shift:", x << 1)   # 24
print("Right Shift:", x >> 1)  # 6
```

---

## Question 2

### a) Sum of Digits using User-Defined Function
```python
def sum_of_digits(n):
    n = abs(n)           # handle negative numbers
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

num = int(input("Enter a number: "))
result = sum_of_digits(num)
print(f"Sum of digits of {num} is: {result}")
```

### b) Check Prime Number
```python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

num = int(input("Enter a number: "))
if is_prime(num):
    print(f"{num} is a Prime number")
else:
    print(f"{num} is NOT a Prime number")
```

---

## Question 3 — Titanic Dataset

```python
import pandas as pd
import matplotlib.pyplot as plt

# a) Import and read dataset
df = pd.read_csv("titanic.csv")

# b) Display rows, shape, descriptive statistics
print("First 5 rows:\n", df.head())
print("\nLast 5 rows:\n", df.tail())
print("\nShape:", df.shape)
print("\nDescriptive Statistics:\n", df.describe())

# c) Bar plot - passengers by gender
gender_counts = df['Sex'].value_counts()
plt.figure(figsize=(6,4))
gender_counts.plot(kind='bar', color=['steelblue','salmon'])
plt.title("Number of Passengers by Gender")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# d) Histogram for Age
plt.figure(figsize=(6,4))
df['Age'].dropna().plot(kind='hist', bins=20, color='green', edgecolor='black')
plt.title("Age Distribution of Passengers")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.grid(True)
plt.tight_layout()
plt.show()

# e) Boxplot for Fare
plt.figure(figsize=(6,4))
df.boxplot(column='Fare')
plt.title("Fare Distribution (Boxplot)")
plt.ylabel("Fare")
plt.grid(True)
plt.tight_layout()
plt.show()
```

---

## Question 4 — Walmart Sales Dataset

```python
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# a) Import and read dataset
df = pd.read_csv("walmart.csv")

# b) Mean, Median, Std Dev, Range, IQR of Weekly_Sales
print("Mean:", df['Weekly_Sales'].mean())
print("Median:", df['Weekly_Sales'].median())
print("Std Dev:", df['Weekly_Sales'].std())
print("Range:", df['Weekly_Sales'].max() - df['Weekly_Sales'].min())
Q1 = df['Weekly_Sales'].quantile(0.25)
Q3 = df['Weekly_Sales'].quantile(0.75)
print("IQR:", Q3 - Q1)

# c) Holiday vs Non-Holiday average sales
holiday_avg = df[df['Holiday_Flag'] == 1]['Weekly_Sales'].mean()
non_holiday_avg = df[df['Holiday_Flag'] == 0]['Weekly_Sales'].mean()
print(f"\nHoliday Avg Sales: {holiday_avg:.2f}")
print(f"Non-Holiday Avg Sales: {non_holiday_avg:.2f}")
print("Interpretation: Sales are higher during holidays" 
      if holiday_avg > non_holiday_avg else "Sales are higher during non-holidays")

# d) Histogram (20 bins) for Weekly_Sales
plt.figure(figsize=(8,5))
df['Weekly_Sales'].plot(kind='hist', bins=20, color='skyblue', edgecolor='black')
plt.title("Distribution of Weekly Sales")
plt.xlabel("Weekly Sales")
plt.ylabel("Frequency")
plt.grid(True)
plt.tight_layout()
plt.show()
# Shape: Right-skewed (most sales are moderate, few very high sales)

# e) KDE plot with mean and median lines + skewness/kurtosis
plt.figure(figsize=(8,5))
df['Weekly_Sales'].plot(kind='kde', color='blue')
plt.axvline(df['Weekly_Sales'].mean(), color='red', linestyle='--', label='Mean')
plt.axvline(df['Weekly_Sales'].median(), color='green', linestyle='--', label='Median')
plt.title("KDE Plot of Weekly Sales")
plt.xlabel("Weekly Sales")
plt.legend()
plt.tight_layout()
plt.show()

skewness = df['Weekly_Sales'].skew()
kurtosis = df['Weekly_Sales'].kurtosis()
print(f"\nSkewness: {skewness:.4f}")
print(f"Kurtosis: {kurtosis:.4f}")
print("Interpretation: Positive skew = right-tailed; distribution is not perfectly normal")
```

---

## Question 5 — Housing Dataset

```python
import pandas as pd
from scipy import stats

df = pd.read_csv("housing.csv")

# a) One-Sample t-test: mean price vs 10,000,000
t_stat, p_val = stats.ttest_1samp(df['price'], 10000000)
print(f"One-Sample t-test: t={t_stat:.4f}, p={p_val:.4f}")
print("Reject H0 - Mean price differs significantly from 10,000,000" 
      if p_val < 0.05 else "Fail to reject H0")

# b) Independent Samples t-test: AC vs no AC + Levene's test
ac = df[df['airconditioning'] == 'yes']['price']
no_ac = df[df['airconditioning'] == 'no']['price']
lev_stat, lev_p = stats.levene(ac, no_ac)
print(f"\nLevene's test: p={lev_p:.4f}")
equal_var = lev_p > 0.05
t2, p2 = stats.ttest_ind(ac, no_ac, equal_var=equal_var)
print(f"Independent t-test: t={t2:.4f}, p={p2:.4f}")
print("AC significantly affects price" if p2 < 0.05 else "No significant difference")

# c) Paired Sample t-test: price vs price_after (5% increase)
df['price_after'] = df['price'] * 1.05
t3, p3 = stats.ttest_rel(df['price'], df['price_after'])
print(f"\nPaired t-test: t={t3:.4f}, p={p3:.4f}")
print("Significant difference after 5% increase" if p3 < 0.05 else "No significant difference")

# d) One-Way ANOVA: price across furnishingstatus
groups = [group['price'].values for _, group in df.groupby('furnishingstatus')]
f_stat, p_anova = stats.f_oneway(*groups)
print(f"\nANOVA: F={f_stat:.4f}, p={p_anova:.4f}")
print("Mean price differs across furnishing categories" 
      if p_anova < 0.05 else "No significant difference")

# e) Chi-Square test: mainroad vs prefarea
contingency = pd.crosstab(df['mainroad'], df['prefarea'])
chi2, p_chi, dof, expected = stats.chi2_contingency(contingency)
print(f"\nChi-Square: chi2={chi2:.4f}, p={p_chi:.4f}, dof={dof}")
print("Significant association between mainroad and prefarea" 
      if p_chi < 0.05 else "No significant association")

"""




















### Databricks Implementation: Mapping SAS Code to PySpark

The following section provides a step-by-step mapping of the given SAS script to its equivalent implementation using PySpark in Databricks.

#### Step 1: Enabling Graphical Output
SAS `ods graphics on;` and `ods graphics off;` are used to manage graphical output. In Databricks, graphical outputs from libraries like Matplotlib or Seaborn are automatically rendered in notebooks.

#### Step 2: Linear Regression on SASHELP.CLASS

SAS Code:
```sas
proc reg data=sashelp.class;
   model Weight = Height;
run;
```
Equivalent PySpark Code:
```python
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression

# Load the data
df_class = spark.read.option("header", "true").csv("/path/to/class.csv")

# Prepare the data for regression
assembler = VectorAssembler(inputCols=["Height"], outputCol="features")
df_class = assembler.transform(df_class)

# Initialize and fit the linear regression model
lr = LinearRegression(featuresCol='features', labelCol='Weight')
lr_model = lr.fit(df_class)

# Display model parameters
print("Coefficients: " + str(lr_model.coefficients))
print("Intercept: " + str(lr_model.intercept))
```

#### Step 3: Creating the USPopulation Dataset

SAS Code:
```sas
data USPopulation;
   input Population @@;
   retain Year 1780;
   Year = Year + 10;
   YearSq = Year*Year;
   Population = Population / 1000;
   datalines;
3929 5308 7239 9638 12866 17069 23191 31443 39818 50155
62947 75994 91972 105710 122775 131669 151325 179323 203211
226542 248710 281422
;
```
Equivalent PySpark Code:
```python
from pyspark.sql import Row

# Create population data and convert to DataFrame
population_data = [
    Row(Population=p) for p in [
        3929, 5308, 7239, 9638, 12866, 17069, 23191, 31443, 39818, 50155,
        62947, 75994, 91972, 105710, 122775, 131669, 151325, 179323, 203211,
        226542, 248710, 281422
    ]
]

df_population = spark.createDataFrame(population_data)

# Add Year, YearSq, and scaled Population
from pyspark.sql.functions import col

df_population = df_population.withColumn("Year", (1780 + (F.monotonically_increasing_id() * 10))) \
                             .withColumn("YearSq", col("Year") * col("Year")) \
                             .withColumn("Population", col("Population") / 1000)
```

#### Step 4: Regression Analysis on USPopulation with Residual Plots

SAS Code:
```sas
proc reg data=USPopulation plots=ResidualByPredicted;
   model Population=Year / r clm cli;
run;
```
Equivalent PySpark Code:
```python
# Prepare the data for regression
assembler_population = VectorAssembler(inputCols=["Year"], outputCol="features")
df_population = assembler_population.transform(df_population)

# Initialize and fit the linear regression model
lr_population = LinearRegression(featuresCol='features', labelCol='Population')

# Fit the model
lr_population_model = lr_population.fit(df_population)

# Print residuals
predictions = lr_population_model.transform(df_population)
residuals = predictions.select("Population", "prediction", (col("Population") - col("prediction")).alias("residual"))

display(residuals)
```

For plotting residuals, use Matplotlib or Seaborn within Databricks Notebook:
```python
import matplotlib.pyplot as plt

residuals_pd = residuals.select("residual").toPandas()
plt.figure(figsize=(10, 6))
plt.hist(residuals_pd['residual'], bins=30)
plt.title('Residual Distribution')
plt.xlabel('Residuals')
plt.ylabel('Frequency')
plt.show()
```

#### Step 5: Final Regression with Quadratic Term

SAS Code:
```sas
proc reg data=USPopulation plots=predictions(X=Year);
   model Population=Year Yearsq;
quit;
```
Equivalent PySpark Code:
```python
# Prepare data including YearSq for regression
assembler_population_quad = VectorAssembler(inputCols=["Year", "YearSq"], outputCol="features")
df_population_quad = assembler_population_quad.transform(df_population)

# Initialize and fit the linear regression model with quadratic term
lr_population_quad = LinearRegression(featuresCol='features', labelCol='Population')

# Fit the model
lr_population_quad_model = lr_population_quad.fit(df_population_quad)

# Print model results
print("Coefficients: " + str(lr_population_quad_model.coefficients))
print("Intercept: " + str(lr_population_quad_model.intercept))
```

This implementation in Databricks using PySpark matches the operations performed in the SAS script, using Spark's MLlib for regression modeling. Each step has been carefully translated to maintain the original logic and flow of data processing and analysis.
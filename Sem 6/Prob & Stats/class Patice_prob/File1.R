data <- read.csv("Data.csv")
head(data)
str(data)          # Structure of data (columns, types)
summary(data)      # Summary statistics
dim(data)          # Dimensions (rows, columns)
sum(is.na(data))              # Total missing values
colSums(is.na(data))          # Missing values per column
names(data)[1] <- "NewName"  # Rename first column
colnames(data) <- c("id", "name", "age")  # Rename all columns
data$age <- as.numeric(data$age)
data$gender <- as.factor(data$name)
data <- unique(data)
subset_data <- data[data$age > 30, ]      # Age > 30
subset_data <- subset(data, gender == "Male")  # Only males
data$age <- scale(data$age)  # Standardize (mean = 0, sd = 1)
data$age_group <- ifelse(data$age > 50, "Senior", "Adult")

# Sample dataset
data <- data.frame(
  gender = c("Male", "Female", "Female", "Male", "Male", "Female", "Female", "Male"),
  age = c(25, 30, 28, 35, 22, 31, 29, 40)  # 40 may be an outlier for 'Male'
)

# Function to remove outliers using IQR method and replace with median
remove_outliers <- function(x) {
  q1 <- quantile(x, 0.25)
  q3 <- quantile(x, 0.75)
  iqr <- q3 - q1
  lower <- q1 - 1.5 * iqr
  upper <- q3 + 1.5 * iqr
  x[x < lower | x > upper] <- median(x, na.rm = TRUE)
  return(x)
}

# Apply outlier correction group-wise (by gender)
library(dplyr)
data_clean <- data %>%
  group_by(gender) %>%
  mutate(age = remove_outliers(age)) %>%
  ungroup()

# Print cleaned data
print(data_clean)

# Generate boxplot (with corrected outliers)
boxplot(age ~ gender, data = data_clean,
        main = "Age Distribution by Gender (Outliers Replaced)",
        xlab = "Gender", ylab = "Age",
        col = c("lightblue", "pink"),
        border = "black")

# Scatter Plot

# Load ggplot2 (make sure it's installed)
library(ggplot2)

# Sample data
data <- data.frame(
  height = c(150, 160, 170, 165, 180, 175, 155, 168),
  weight = c(50, 55, 65, 60, 75, 72, 52, 66)
)

# Scatter plot
ggplot(data, aes(x = height, y = weight)) +
  geom_point(color = "darkgreen", size = 3) +
  labs(
    title = "Height vs Weight",
    x = "Height (cm)",
    y = "Weight (kg)"
  ) +
  theme_minimal()


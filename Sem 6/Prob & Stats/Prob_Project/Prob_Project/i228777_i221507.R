# Load required libraries
library(readr)
library(ggplot2)
library(reshape2)
library(dplyr)
data <- read.csv("dirty_cafe_sales.csv")

# View structure and first few rows
str(data)
head(data)

#-----------------------------------------------


#step 3 descriptive statistics

# Load dataset
data <- read.csv("dirty_cafe_sales.csv", na.strings = c("", "NA"))
# Check the column names of the dataset
colnames(data)
# Clean the columns by removing non-numeric characters

data$Quantity <- as.numeric(gsub("[^0-9]", "", data$Quantity))
data$Price.Per.Unit <- as.numeric(gsub("[^0-9.]", "", data$Price.Per.Unit))  # Remove everything except digits and decimal points
data$Total.Spent <- as.numeric(gsub("[^0-9.]", "", data$Total.Spent))

# Check for any NAs after cleaning
sum(is.na(data$Quantity))  # Check for NA values after conversion
sum(is.na(data$Price.Per.Unit))
sum(is.na(data$Total.Spent))

# Summary statistics for numerical variables
summary(data[, c("Quantity", "Price.Per.Unit", "Total.Spent")])



# Count categorical variables
table(data$Category)
table(data$Product)
#-----------------------------------------------

# step 4 Data processing

# Handling Missing values

# Check for missing values
colSums(is.na(data))

# Remove rows with missing values in selected columns
# Remove rows with missing values across all columns
data_clean <- na.omit(data)

# Check the missing values again to confirm
colSums(is.na(data_clean))

#.....................................


# number of rows before duplicating
nrow(data_clean)

#Removing Duplicate Values
data_clean <- data_clean[!duplicated(data_clean), ]

# number of rows after duplicating
nrow(data_clean) # same result as there were no duplicate rows in the data set

#...........................................

# Check the structure of the dataset before conversion
str(data_clean)

class(data_clean$Payment.Method)  # Will return "factor" if already a factor

# Convert categorical columns to factors
data_clean$Payment.Method <- as.factor(data_clean$Payment.Method)
data_clean$Location <- as.factor(data_clean$Location)

# Check the structure of the dataset to confirm the conversion
str(data_clean)
#confirming the conversion
summary(data_clean$Location)
summary(data_clean$Payment.Method)

#..............................................
#DETECTING OUTLIERS

# Boxplot for Quantity
boxplot(data_clean$Quantity, 
        main = "Boxplot of Quantity", 
        col = "lightblue", 
        horizontal = TRUE, 
        xlab = "Quantity")

# Boxplot for Price.Per.Unit
boxplot(data_clean$Price.Per.Unit, 
        main = "Boxplot of Price Per Unit", 
        col = "lightgreen", 
        horizontal = TRUE, 
        xlab = "Price Per Unit")

# Boxplot for Total.Spent
boxplot(data_clean$Total.Spent, 
        main = "Boxplot of Total Spent", 
        col = "lightcoral", 
        horizontal = TRUE, 
        xlab = "Total Spent")

# IQR method for detecting outliers

# For Quantity
Q1_quantity <- quantile(data_clean$Quantity, 0.25)
Q3_quantity <- quantile(data_clean$Quantity, 0.75)
IQR_quantity <- Q3_quantity - Q1_quantity
lower_bound_quantity <- Q1_quantity - 1.5 * IQR_quantity
upper_bound_quantity <- Q3_quantity + 1.5 * IQR_quantity

# Detect outliers for Quantity
outliers_quantity <- data_clean[data_clean$Quantity < lower_bound_quantity | data_clean$Quantity > upper_bound_quantity, ]
nrow(outliers_quantity)  # Count of outliers in Quantity column

# For Price.Per.Unit
Q1_price <- quantile(data_clean$Price.Per.Unit, 0.25)
Q3_price <- quantile(data_clean$Price.Per.Unit, 0.75)
IQR_price <- Q3_price - Q1_price
lower_bound_price <- Q1_price - 1.5 * IQR_price
upper_bound_price <- Q3_price + 1.5 * IQR_price

# Detect outliers for Price.Per.Unit
outliers_price <- data_clean[data_clean$Price.Per.Unit < lower_bound_price | data_clean$Price.Per.Unit > upper_bound_price, ]
nrow(outliers_price)  # Count of outliers in Price.Per.Unit column

# For Total.Spent
Q1_total <- quantile(data_clean$Total.Spent, 0.25)
Q3_total <- quantile(data_clean$Total.Spent, 0.75)
IQR_total <- Q3_total - Q1_total
lower_bound_total <- Q1_total - 1.5 * IQR_total
upper_bound_total <- Q3_total + 1.5 * IQR_total

# Detect outliers for Total.Spent
outliers_total <- data_clean[data_clean$Total.Spent < lower_bound_total | data_clean$Total.Spent > upper_bound_total, ]
nrow(outliers_total)  # Count of outliers in Total.Spent column



# Remove outliers for Total.Spent
data_clean_no_outliers_total <- data_clean[!(data_clean$Total.Spent < lower_bound_total | data_clean$Total.Spent > upper_bound_total), ]

# Check the number of rows after removing outliers
nrow(data_clean_no_outliers_total)

# Now detect outliers again in the cleaned dataset
outliers_total_cleaned <- data_clean_no_outliers_total[data_clean_no_outliers_total$Total.Spent < lower_bound_total | data_clean_no_outliers_total$Total.Spent > upper_bound_total, ]
nrow(outliers_total_cleaned)  # Count of outliers in the cleaned dataset

#..................................................
colnames(data)
# Assuming your original dataset is named 'data'
data_clean_no_outliers <- data[, c("Transaction.ID", "Item", "Quantity", "Price.Per.Unit", "Total.Spent", "Payment.Method", "Location", "Transaction.Date")]


# Standardize numerical features
data_clean_no_outliers$Quantity <- scale(data_clean_no_outliers$Quantity)
data_clean_no_outliers$Price.Per.Unit <- scale(data_clean_no_outliers$Price.Per.Unit)
data_clean_no_outliers$Total.Spent <- scale(data_clean_no_outliers$Total.Spent)

# Check if the scaling was successful
summary(data_clean_no_outliers$Quantity)
summary(data_clean_no_outliers$Price.Per.Unit)
summary(data_clean_no_outliers$Total.Spent)




#-----------------------------------------------------
#step 5
# Check column names

colnames(data_clean_no_outliers)


#creating a bar chart for the Item column (or any categorical variable) to visualize the distribution of items sold.
ggplot(data_clean_no_outliers, aes(x = Item)) +
  geom_bar(fill = "skyblue", color = "black") +
  theme_minimal() +
  labs(title = "Bar Chart of Items Sold", x = "Item", y = "Count") +
  theme(axis.text.x = element_text(angle = 90, hjust = 1))  # Rotate x-axis labels for better readability
#..............................................
#Pie Chart
#A pie chart for Location to visualize how sales are distributed across in-store and takeaway.
location_counts <- table(data_clean_no_outliers$Location)
pie(location_counts, labels = paste(names(location_counts), "\n", location_counts),
    col = c("lightblue", "lightgreen", "lightcoral"),
    main = "Pie Chart of Locations")

#.................................................
#Histogram
#A histogram of Quantity to observe the distribution of quantities sold.

ggplot(data_clean_no_outliers, aes(x = Quantity)) +
  geom_histogram(fill = "lightblue", color = "black", bins = 30) +
  theme_minimal() +
  labs(title = "Histogram of Quantity Sold", x = "Quantity", y = "Frequency")
#................................................
#Scatter Plot
#A scatter plot between Quantity and Total.Spent to understand the relationship between the quantity of items sold and total money spent.
ggplot(data_clean_no_outliers, aes(x = Quantity, y = Total.Spent)) +
  geom_point(color = "blue") +
  theme_minimal() +
  labs(title = "Scatter Plot of Quantity vs Total Spent", x = "Quantity", y = "Total Spent")
summary(data_clean_no_outliers$Quantity)
summary(data_clean_no_outliers$Total.Spent)
#....................................................
#Distribution Plot
#A distribution plot for Total.Spent to visualize its distribution.
library(ggplot2)

ggplot(data_clean_no_outliers, aes(x = Total.Spent)) +
  geom_density(color = "red", linewidth = 1) +
  theme_minimal() +
  labs(title = "Distribution Plot of Total Spent", x = "Total Spent", y = "Density")

#.........................................................
#Density Plot
#A density plot for Price.Per.Unit to observe the smooth distribution.
ggplot(data_clean_no_outliers, aes(x = Price.Per.Unit)) +
  geom_density(fill = "lightblue", color = "black", alpha = 0.5) +
  theme_minimal() +
  labs(title = "Density Plot of Price Per Unit", x = "Price Per Unit", y = "Density")
#...............................................................
#Pair Plot
colnames(plot_data) <- make.names(colnames(plot_data))

#A pair plot for all numerical variables (Quantity, Price.Per.Unit, Total.Spent) to visualize relationships between all numerical features.
plot_data <- data_clean_no_outliers[, c("Quantity", "Price.Per.Unit", "Total.Spent", "Location")]

# Ensure column names are syntactically valid
colnames(plot_data) <- make.names(colnames(plot_data))

# Ensure Location is a factor
plot_data$Location <- as.factor(plot_data$Location)
str(plot_data)


# Force columns to be numeric vectors
plot_data$Quantity <- as.numeric(plot_data$Quantity)
plot_data$Price.Per.Unit <- as.numeric(plot_data$Price.Per.Unit)
plot_data$Total.Spent <- as.numeric(plot_data$Total.Spent)

# Confirm they are no longer matrices
str(plot_data)


# First need the 'GGally' package for pair plot


library(GGally)

ggpairs(
  data = plot_data,
  columns = 1:3,  # These are the numeric columns
  mapping = aes(color = Location),  # Color based on Location
  upper = list(continuous = wrap("points", alpha = 0.7)),
  lower = list(continuous = wrap("smooth", alpha = 0.4, method = "lm")),
  diag = list(continuous = wrap("densityDiag", alpha = 0.5))
)

#............................................
# Heatmap
#A heatmap of the correlation matrix of numerical variables to explore relationships between numerical features.
# Compute correlation matrix
cor_matrix <- cor(data_clean_no_outliers[, c("Quantity", "Price.Per.Unit", "Total.Spent")])

# Plot heatmap
library(ggplot2)
library(reshape2)
cor_matrix_melted <- melt(cor_matrix)
ggplot(cor_matrix_melted, aes(Var1, Var2, fill = value)) +
  geom_tile(color = "white") +
  theme_minimal() +
  scale_fill_gradient2(
    midpoint = 0, low = "blue", high = "red", mid = "white", 
    limits = c(-1, 1), name = "Correlation"
  ) +
  labs(title = "Heatmap of Correlation Matrix", x = "", y = "") +
  theme(axis.text.x = element_text(angle = 45, vjust = 1, hjust = 1))

#---------------------------

# visualization 1:

library(ggplot2)
library(plotly)
# Static ggplot
p <- ggplot(data_clean_no_outliers, aes(x = Total.Spent)) +
  geom_density(color = "red", linewidth = 1) +
  theme_minimal() +
  labs(title = "Distribution Plot of Total Spent", x = "Total Spent", y = "Density")

# Convert to interactive plot using plotly
interactive_plot <- ggplotly(p)

# Show the interactive plot
interactive_plot




# visualization 2:

# Load libraries
library(dplyr)
library(lubridate)
library(plotly)
# Convert scaled columns back to numeric vectors
data_clean_no_outliers$Quantity <- as.numeric(data_clean_no_outliers$Quantity)
data_clean_no_outliers$Price.Per.Unit <- as.numeric(data_clean_no_outliers$Price.Per.Unit)
data_clean_no_outliers$Total.Spent <- as.numeric(data_clean_no_outliers$Total.Spent)


# Convert dates using lubridate (handles formats like "5/16/2023")
data_clean_no_outliers$Transaction.Date <- mdy(data_clean_no_outliers$Transaction.Date)

# Remove rows with invalid dates
data_clean_no_outliers <- data_clean_no_outliers[!is.na(data_clean_no_outliers$Transaction.Date), ]

# Aggregate daily sales
daily_sales <- data_clean_no_outliers %>%
  group_by(Transaction.Date) %>%
  summarise(Total.Sales = sum(Total.Spent))

# Check aggregated data
head(daily_sales)


# Create animated time-series plot
animated_plot <- daily_sales %>%
  plot_ly(
    x = ~Transaction.Date,
    y = ~Total.Sales,
    type = 'scatter',
    mode = 'lines+markers',
    frame = ~Transaction.Date,  # Animation frame
    hoverinfo = 'text',
    text = ~paste(
      "Date: ", format(Transaction.Date, "%b %d, %Y"), 
      "<br>Total Sales: $", round(Total.Sales, 2)
    )
  ) %>%
  layout(
    title = "Daily Sales Over Time (Interactive Animation)",
    xaxis = list(title = "Date"),
    yaxis = list(title = "Total Sales ($)"),
    updatemenus = list(
      list(
        type = "buttons",
        x = 0.1, y = 1.15,
        buttons = list(
          list(
            label = "▶ Play",
            method = "animate",
            args = list(
              NULL, 
              list(frame = list(duration = 100, redraw = TRUE), fromcurrent = TRUE)
            )
          ),
          list(
            label = "⏸ Pause",
            method = "animate",
            args = list(
              NULL, 
              list(frame = list(duration = 0, redraw = TRUE), mode = "immediate")
            )
          )
        )
      )
    )
  ) %>%
  animation_opts(
    frame = 100,  # Milliseconds per frame
    transition = 50,  # Transition smoothness
    redraw = TRUE
  )

# Display the plot
animated_plot
# Save as standalone HTML file
htmlwidgets::saveWidget(
  widget = animated_plot,
  file = "Interactive_Sales_Visualization.html",
  selfcontained = TRUE
)






# Chi-square analysis for file2.xlsx
if (!require(readxl, quietly = TRUE)) {
  install.packages("readxl", repos = "https://cloud.r-project.org")
  library(readxl)
}

# Load survey data
file_path <- "file2.xlsx"
data <- read_excel(file_path)

# Define independent and dependent variables for chi-square tests
independent_vars <- c(
  "2. Gender:",
  "3. What is your professional status?"
)

dependent_vars <- c(
  "Q1. Have you heard of e-cigarettes or vaping?",
  "Q2. Are you aware that vaping is used as an alternative to traditional smoking?",
  "Q3. Do you know that e-cigarettes contain nicotine and/or harmful chemicals?",
  "Q4. Are you aware of any studies linking vaping to oral health effects?",
  "Q5. Have you ever received formal education or training on vaping and its effects on oral health?",
  "Please indicate how much you agree or disagree with the following statements about the clinical and harmful effects of vaping on oral health. [Vaping is less harmful than traditional smoking.]",
  "Please indicate your level of agreement with the following statements about the responsibilities of dental professionals and the regulation of vaping. [Dental professionals should routinely ask patients about vaping.]",
  "Please indicate how frequently you perform or observe the following practices related to vaping in your clinical setting. [How often do you ask your patients about e-cigarette use during history taking?]"
)

# Function to perform chisq test safely
run_chisq <- function(x, y) {
  df_sub <- na.omit(data[, c(x, y)])
  table_xy <- table(df_sub[[x]], df_sub[[y]])
  if (any(dim(table_xy) < 2)) {
    return(list(N = sum(table_xy), chi2 = NA, df = NA, p = NA, note = "Not enough categories"))
  }
  test <- tryCatch(
    chisq.test(table_xy, correct = FALSE),
    warning = function(w) {
      chisq.test(table_xy, correct = FALSE, simulate.p.value = TRUE, B = 10000)
    },
    error = function(e) {
      return(list(N = sum(table_xy), chi2 = NA, df = NA, p = NA, note = e$message))
    }
  )
  if (is.list(test) && !inherits(test, "htest")) {
    return(test)
  }
  return(list(N = sum(table_xy), chi2 = round(unname(test$statistic), 3), df = test$parameter, p = round(test$p.value, 4), note = ifelse(any(test$expected < 5), "Some expected counts < 5", "")))
}

results <- data.frame(
  Independent = character(0),
  Dependent = character(0),
  N = integer(0),
  Chi2 = numeric(0),
  df = integer(0),
  p_value = numeric(0),
  Note = character(0),
  stringsAsFactors = FALSE
)

for (ind in independent_vars) {
  for (dep in dependent_vars) {
    res <- run_chisq(ind, dep)
    results <- rbind(results, data.frame(
      Independent = ind,
      Dependent = dep,
      N = res$N,
      Chi2 = res$chi2,
      df = res$df,
      p_value = res$p,
      Note = res$note,
      stringsAsFactors = FALSE
    ))
  }
}

# Print results in a reference-style table
cat(sprintf("%-40s %-70s %5s %8s %5s %8s %s\n",
            "Independent", "Dependent", "N", "Chi2", "df", "p", "Note"))
cat(strrep("-", 150), "\n")
for (i in seq_len(nrow(results))) {
  cat(sprintf("%-40s %-70s %5d %8.3f %5d %8.4f %s\n",
              results$Independent[i],
              substr(results$Dependent[i], 1, 70),
              results$N[i],
              ifelse(is.na(results$Chi2[i]), 0, results$Chi2[i]),
              ifelse(is.na(results$df[i]), 0, results$df[i]),
              ifelse(is.na(results$p_value[i]), NA, results$p_value[i]),
              results$Note[i]))
}

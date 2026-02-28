library(tidyverse)
library(lubridate)

# Import the dataset
# I'm reading without headers first to handle the extra rows easily
data <- read_csv("creativity.csv", col_names = FALSE, show_col_types = FALSE)

# The first row contains the actual headers
headers <- data[1, ]
colnames(data) <- as.character(headers)

# Remove the first 3 rows (header row and the 2 metadata rows)
# The actual data starts from row 4
clean_df <- data[-c(1, 2, 3), ]

# Filter the data to keep only valid responses
# We only want anonymous users who gave consent
clean_df <- clean_df %>%
  filter(DistributionChannel == "anonymous" & Consent == "1")

# Remove columns that we don't need anymore
clean_df <- clean_df %>%
  select(-Status, -DistributionChannel, -Q_DuplicateRespondent)

# Change column types
# Fix the date columns
clean_df$StartDate <- ymd_hms(clean_df$StartDate)
clean_df$EndDate <- ymd_hms(clean_df$EndDate)
clean_df$RecordedDate <- ymd_hms(clean_df$RecordedDate)

# Convert demographic columns to numbers
clean_df$Demo_Age <- as.numeric(clean_df$Demo_Age)
clean_df$Demo_Gender <- as.numeric(clean_df$Demo_Gender)
clean_df$Demo_Study_Year <- as.numeric(clean_df$Demo_Study_Year)
# Convert finished to logical
clean_df$Finished <- as.logical(as.numeric(clean_df$Finished))

# Save the cleaned file
write_csv(clean_df, "creativity_cleaned.csv")

library(tidyverse)

# Load data
df <- read_csv("creativity.csv")

# Prepare data
analysis_df <- df %>%
  mutate(
    # 1=Sci, 2=Sci, others=Hum
    Background = case_when(
      Edu_Bac_Type %in% c(1, 2) ~ "Scientific",
      TRUE ~ "Humanities"
    ),

    # Sum scores for ICI and convert to percentage (13 questions * 5 points max = 65)
    ICI = (rowSums(
      select(., starts_with("Perception_"), starts_with("Openness_")),
      na.rm = TRUE
    ) /
      65) *
      100,

    # Count non-empty text boxes
    Fluency = rowSums(
      !is.na(select(
        .,
        starts_with("Divergent_Bucket_"),
        starts_with("Divergent_Rain_")
      ))
    )
  )

# Simulate groups for Blau Index
set.seed(123)
analysis_df$GroupID <- sample(rep(
  1:(nrow(analysis_df) / 3 + 1),
  each = 3,
  length.out = nrow(analysis_df)
))

# Group stats
group_stats <- analysis_df %>%
  group_by(GroupID) %>%
  summarise(
    p_sci = mean(Background == "Scientific"),
    p_hum = mean(Background == "Humanities"),
    Blau_Index = 1 - (p_sci^2 + p_hum^2),
    Avg_Fluency = mean(Fluency)
  )

# --- Graphs ---

# 1. Backgrounds
p1 <- ggplot(analysis_df, aes(x = Background, fill = Background)) +
  geom_bar() +
  theme_minimal() +
  labs(title = "Backgrounds", y = "Count")

# 2. ICI Distribution
p2 <- ggplot(analysis_df, aes(x = ICI)) +
  geom_histogram(binwidth = 5, fill = "#DC143C", color = "white") +
  theme_minimal() +
  scale_x_continuous(limits = c(0, 100)) +
  labs(title = "ICI Scores (%)", x = "Score (0-100%)")

# 3. Fluency
p3 <- ggplot(analysis_df, aes(x = Background, y = Fluency, fill = Background)) +
  geom_boxplot() +
  theme_minimal() +
  labs(title = "Fluency by Background")

# 4. Diversity vs Performance
p4 <- ggplot(group_stats, aes(x = Blau_Index, y = Avg_Fluency)) +
  geom_point() +
  geom_smooth(method = "lm") +
  theme_minimal() +
  labs(title = "Diversity vs Fluency", x = "Blau Index", y = "Avg Fluency")

# Show graphs
print(p1)
print(p2)
print(p3)
print(p4)

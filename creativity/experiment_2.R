# Celestin Hakorimana and Jethro Ashi
# Load dataset
data(mtcars)
df <- mtcars
#Data management and structure for ex1 and ex2

View(df)
head(df)
df$mpg
df[5, 3]
g <- is.numeric(df$mpg)
f <- as.character(df$mpg)
f <- as.numeric(df$mpg)
b <- rm(g)
# part 2
# install packages
library(dplyr)
data(airquality)
dt <- airquality

# ex 3
head(dt)
# select funtion
sel_col <- dt %>%
  select(Ozone)
# rename function
rename_col <- dt %>%
  rename("Solar_Radiation" = "Solar.R")
# slice function

slice_col <- dt %>%
  slice(2) # we slide index 2 and we got row 2 from dataset.
# ex 4 filter, mutate and summarise

filter_col <- dt %>%
  filter(dt$Ozone < 20) # it give us less than 20 for ozone column.
mutate_col <- dt %>%
  mutate(Ozone_times = Ozone * 2) # we created new column by multiply 2 for ozone column.
dt <- dt %>%
  mutate(
    Category = case_when(
      Ozone <= 15 ~ 'low',
      Ozone > 15 & Ozone <= 20 ~ 'medium',
      Ozone > 20 ~ 'high'
    )
  )

dt <- dt %>%
  group_by(Category) # we categorized Ozone column to low , medium and high.


dt %>%
  summarise(
    mean_temp = mean(Temp),
    sd_temp = sd(Temp)
  ) # we summarized the temperature by mean and standard deviation.


# Part 2 Descriptive Staistics
install.packages("psysh")
library(psych)
data(iris)
db <- iris

# exercise 5
summary(db)
describe(db) #

# part 4 Statisticat Tests
a <- data(airquality)
data(iris)
b <- iris
data(sleep)
c <- sleep
d <- data(mtcars)
# ex 6
a <- as.data.frame(airquality)
mean_temp <- a %>%
  summarize(mean_month = mean(Temp, na.rm = TRUE))
t_test_a <- t.test(a$Temp, mu = 77.88) # one-sample t-test.

t_test_b <- t.test(b$Petal.Length, b$Petal.Width) # 6b for independent t test

group1 <- c$extra[c$group == "1"]
group2 <- c$extra[c$group == "2"]
t_test_c <- t.test(group1, group2, paired = TRUE) # 6b for paired t test
# ex 7
t <- Titanic
tab <- table(t)
chisq.test(tab)
# ex 8
cor(df$mpg, df$cyl) # negative correlation of - 0.85
model <- lm(df$mpg ~ df$wt)
summary(model)

# part 5 visualizations -ggplot 2
install.packages("ggplot2")
library(ggplot2)

# ex 9a
ggplot(mtcars, aes(x = factor(cyl), y = wt, fill = factor(cyl))) +
  geom_density()
# ex 9 b
ggplot(
  iris,
  aes(x = factor(Petal.Length), y = Petal.Width, fill = factor(Petal.Length))
) +
  geom_boxplot()

# ex 10

ggplot(mtcars, aes(wt, mpg, col = factor(am))) +
  geom_point() +
  geom_smooth(method = lm, se = TRUE, level = 0.97) +
  labs(
    title = "Car weight vs fuel efficiency",
    x = " car Weight ",
    y = "Fuel efficiency",
  ) +
  theme_minimal()


# Capstone challenge
data(mtcars)
df <- mtcars
head(df)
summary(df)
df <- df %>%
  mutate(cyl = as.integer(cyl))

# ex 2

df_select <- df %>%
  select(mpg, hp, wt, cyl) %>%
  filter(hp > 100) %>%
  mutate(efficiency = mpg / wt)

# ex 3
describe(df_select) # it is skewed to positive

# ex 4
t.test(df_select$mpg, mu = 20) # t is negative of -2.88

# ex 5
cor(df_select$hp, df_select$mpg, method = "pearson") # negative correlation

# ex 6

ggplot(df_select, aes(x = hp, y = mpg)) +
  geom_point(aes(color = cyl), size = 3) +
  geom_smooth(method = "lm", se = TRUE) +
  labs(
    title = "Horsepower vs. Fuel Efficiency",
    subtitle = "Filtered for cars with > 100 HP",
    x = "Horsepower (hp)",
    y = "Miles Per Gallon (mpg)",
    color = "Cylinders"
  ) +
  theme_minimal()

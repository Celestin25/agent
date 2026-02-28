# Celestin hakorimana , Jethro Ashi
## exercises 0##
##############
# three variables
# numeric variable
a <- 10
b <- 3
# character variable
name <- 'celestin'
# computing values from variables above
c <- a + b
print(c)
d <- a * b
print(d)
e <- a / b
print(e)
# 9 print a sentence that says
print(paste("Hello , my name is ", name))
# 10 removing one variable
rm(name)
#print(name)
# 11 ?mean() does the average of arithmetic of the values in variable

######### exercise 1 creating and instpecting vectors###########
# creating a numeric vector
numeric <- c(2, 3, 4, 6, 9)
## creating character vectors
country <- c('nigeria', 'rwanda', 'morocco')
## report
## the length of each vector
length_numeric <- length(numeric)
length_country <- length(country)
# 5 the first and last element each
index_1_numeric <- numeric[1]
index_last_numeric <- numeric[5]
index_1_country <- country[1]
index_last_country <- country[3]
# 6 change one element using indexing
numeric[2] <- 10
#print(numeric)
#  7 mean of the numeric vector.
average <- mean(numeric)
print(average)

########   exercise 2 ##############

x <- c(10, 20, "30")
y <- c(TRUE, FALSE, TRUE)

# type of x
print(typeof(x)) # character
# convert x into numeric vector as x_num
x_num <- as.numeric(numeric)
print(x_num)
# multiply x_num by  2
m_x_num <- x_num * 2
print(m_x_num)
# create logical vector indicating  whether elements of x_num are greater than 15
p <- x_num > 15
print(p)
# R is originally treated x as character because vector can be both numeric and string.
# #### exercises 3 #######
# 1 load the dataset

dataset <- data(mtcars)
##  3 and 4 report the number of rows and columns
number_rows <- str(mtcars) # 32 rows and 11 columns

# 5 Identify the type of variable miles per gallon= numeric, number of cylinders= numeric and Displacement = numeric
# 6 extract one column using $
column <- mtcars$mpg
print(column)
# 7 extracting the same column using indexing.
index <- mtcars[1]
print(index)

# 8 renaming two variables
cylinder <- mtcars %>%
    rename(cylinder = cyl)

miles <- mtcars %>%
    rename(miles_per_galon = mpg)
######### exercise 4 dplyr ##########
#### 1 select a subset of relevant variables
selected_variable <- mtcars %>%
    select(1:5)
#### 2 filter observations based on at least one logical condition.
filter_variable <- mtcars %>%
    filter(mpg == 21) %>%
    select(1:5)
### 3 create new variable using mutute()
new_disp <- mtcars %>%
    mutate(
        displacement = disp * 2
    )
### 4 group the data by one variable and compute a group_level mean
grouped_data <- mtcars %>%
    pull(gear)

mean_gear <- mean(grouped_data)

##### exercise 5 control flow in practice #####
# 1 choose one numeric variable

# 2,3,4 tasks
grouped_data <- mtcars %>%
    pull(gear)
for (i in range(grouped_data)) {
    if (i > mean_gear) {
        print("Above average")
    } else {
        print("below or equal to average")
    }
}

#### using while loop
i <- 1
while (i < length(grouped_data)) {
    if (i > mean_gear) {
        print("Above average")
    } else {
        print("below or equal to average")
    }
    i <- i + 1
}
#### the loop runs until condition is met so forgetting it,will cause loop to run infinity.

##### exercise 6 writing functions
vector_1 <- c(2, 3, 4, 5, 7, 9)
vector_2 <- mean(vector_1)
is_above_mean <- function(a, b) {
    if (a > vector_2) {
        return("TRUE")
    } else {
        return("FALSE")
    }
}
is_above_mean(2, vector_2)
## using function inside loop 4 and 5
result <- c()
for (y in vector_1) {
    funct <- is_above_mean(y, vector_2)
    result <- c(result, funct)
}
print(result)

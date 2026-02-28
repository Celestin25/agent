die <- c(rep(1, 2), rep(2, 6), rep(3, 4), rep(4, 6), rep(5, 1), rep(6, 1))
plot(die)
outcomes <- c(2,6,4,6,1,1)
counts <- c(1,2,3,4,5,6)
#mode 2 and 4 
mode <- outcomes[which.max(counts)]
# N-1 because it sample not 
(2:10)
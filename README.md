# LEETCODE
Leetcode answer that i learned and solved

## leet3.py
   --> used slinding window protocol,took two pointer(left and right) and then iterated through the string using r and used set to store data and each time there comes a value thats already present in the set then it will increment the let value and remove the letter from the set ( it will remove the values that are present before the value ) and finally after each iteration it will update the result length and comapre the result with previous result legnth using max(res,right-left+1)

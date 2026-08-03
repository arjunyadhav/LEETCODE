# LEETCODE
Leetcode answer that i learned and solved

## leet3.py(LONGEST SUBSTRING IN A STRING WITHOUT REPEATATION)
   --> used slinding window protocol,took two pointer(left and right) and then iterated through the string using r and used set to store data and each time there comes a value thats already present in the set then it will increment the let value and remove the letter from the set ( it will remove the values that are present before the value ) and finally after each iteration it will update the result length and comapre the result with previous result legnth using max(res,right-left+1)

## leet9.py(PALLINDROME NUMBER)
   --> used two point left and right and each time left and right value is checked and if they are same then the process continues by removing the first and last digit else it is shown False and for negetive number its False from the begening

## leet14.py(LONGEST COMMON PREFIX)
   --> to find the longest common pefix first take a first string as limit and refernce and after check each letter of the string throgh all the wordsin the list and then if there exist any word which does not have same letter then return result and also return if the length of the string has reached same a the loop

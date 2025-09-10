def fib_dp(n,mem={}):
    if n in mem:
        return mem[n]
  
    if n<=1:
        return n
    
    mem[n]=fib_dp(n-1,mem)+fib_dp(n-2,mem)
    return mem[n]

print(fib_dp(6))  #it will print 8  O(n) instead of O(2^n)

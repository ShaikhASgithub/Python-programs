# # Walrun Operator
# allows you to assign valyes to the variable as part 
# of an expression. This operator, named for its resemablance to the eyes
# and tusks of walrus is officially called the assignment expression

if(n :=len([1,2,3,4,5]))> 3:
    print(f"List is too long({n} elements , expected <= 3)")
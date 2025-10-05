item1 =45.50
item2  =30.75
item3 =25.25

budget =100

total_cost=item1+item2+item3


print("Total cost of all items:", total_cost)

print("your budget:", budget)

if total_cost <= budget:
    print("you need",total_cost-budget,"more to afford all items")
elif total_cost > budget:
    print("You have",budget-total_cost,"left after buying the items")
else:
    print("you spent exactly your budget!")

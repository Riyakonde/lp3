def fractional_knapsack(weight,value,capacity):
 n=len(value)
 ratio=[]
 
 for i in range(n):
     if weight[i]==0:
         print(f"skipping item{i+1}")
         continue
     ratio.append((value[i]/weight[i],i))
 ratio.sort(reverse=True)
 
 total_value=0
 fraction=[0.0]*n
 for r,i in ratio:
     if capacity==0:
         break
     
     if weight[i]<=capacity:
         total_value+=value[i]
         capacity-=weight[i]
         fraction[i]=1
     else:
         fract=capacity/weight[i]
         total_value+=value[i]*fract
         fraction[i]=fract
         capacity=0
 return total_value,fraction
 
if __name__=="__main__":
    n=int(input("enter number of items"))
    values=[]
    weight=[]
    
    for i in range(n):
        val=float(input(f"enter value of item {i+1}"))
        wei=float(input(f"enter weight of item {i+1}"))
        values.append(val)
        weight.append(wei)
        
    capacity=float(input("enter max capacity: "))
    
    max_value,fractions=fractional_knapsack(weight,values,capacity)
    
    print("\nItem | value | weight | fraction taken")
    for i in range(n):
        print(f"{i+1:4d} | {values[i]:6.2f} | {weight[i]:7.2f} | {fractions[i]:14.2f}")
        
    print(f"maximum value obtained is :{max_value}")

    

         
         
     
 
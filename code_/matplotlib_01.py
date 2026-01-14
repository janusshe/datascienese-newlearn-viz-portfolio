import matplotlib.pyplot as plt

days = list(range(1,31))
sales = [30,323,3,2,3,32,3,323,323,23,
         323,323,21,11,324,43,43,4322,3,342,
         345,65,3,654,545,545,45,23,4323,432
         ]

plt.figure(figsize=(10,6))
plt.bar(days,sales,color='lightblue',alpha=0.7,label='Daily Sales')
plt.plot(days,sales,color='blue',marker='o',label='Trend')

plt.title('Daily Sales for a month')
plt.xlabel('Day')
plt.ylabel('Sales')
plt.legend()

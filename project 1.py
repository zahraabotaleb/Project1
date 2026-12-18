import pandas as pd
import matplotlib.pyplot as plt
data = {
    'Student': ['Ali', 'Sara', 'Omar', 'Mona', 'Yara'],
    'Math': [85, 90, 70, 95, 80],
    'English': [75, 85, 80, 90, 88]
}
df = pd.DataFrame(data)
print(df)
df['Average'] = (df['Math'] + df['English']) / 2
print("\nStudent Average Grades:")
print(df[['Student', 'Average']])
plt.bar(df['Student'], df['Average'])
plt.title('Student Performance Analysis')
plt.xlabel('Students')
plt.ylabel('Average Grade')
plt.show()
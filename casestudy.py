import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import arabic_reshaper
from bidi.algorithm import get_display

# Arabic text preprocessing
reshaped_text = arabic_reshaper.reshape(u'لغةٌ عربيّة')
artext = get_display(reshaped_text)


df1 = pd.read_excel(r"C:\Users\ahmed\Documents\DS tools\case study 1\studentcourses.xlsx", sheet_name="الهندسة")
df2 = pd.read_excel(r"C:\Users\ahmed\Documents\DS tools\case study 1\studentcourses.xlsx", sheet_name="حاسب الي")
df3 = pd.read_excel(r"C:\Users\ahmed\Documents\DS tools\case study 1\studentcourses.xlsx", sheet_name="العلوم الادارية")
df4 = pd.read_excel(r"C:\Users\ahmed\Documents\DS tools\case study 1\studentcourses.xlsx", sheet_name="صيدلة وطب اسنان")
df5 = pd.read_excel(r"C:\Users\ahmed\Documents\DS tools\case study 1\studentcourses.xlsx", sheet_name="علوم طبية ")
df = pd.concat([df1,df2,df3,df4,df5])

df = df[["رقم الطالب","اسم المقرر"]]
df['اسم المقرر'].dropna(inplace=True)
df['رقم الطالب'].dropna(inplace=True)
df.drop_duplicates(inplace=True)




student_courses = {}
for _, row in df.iterrows():
    student_id = row["رقم الطالب"]
    course_name = row["اسم المقرر"]
    # Arabic reshaping
    reshaped_name = arabic_reshaper.reshape(str(course_name))
    course_name_display = get_display(reshaped_name)

    student_courses.setdefault(student_id, set()).add(course_name_display)
print(student_courses)

G = nx.Graph()

all_courses = set(course for courses in student_courses.values() for course in courses)

G.add_nodes_from(all_courses)

for courses in student_courses.values():
    course_list = list(courses)
    for i in range(len(course_list)):
        for j in range(i + 1, len(course_list)):
            G.add_edge(course_list[i], course_list[j])

coloring = nx.coloring.greedy_color(G, strategy="largest_first")

for course, timeslot in sorted(coloring.items(), key=lambda x: x[1]):
    print(f"Course {course} -> Time Slot {timeslot} -> Number of students: {G.degree(course)}")

strategies = ["largest_first", "random_sequential", "smallest_last", "independent_set"]

for strategy in strategies:
    coloring = nx.coloring.greedy_color(G, strategy=strategy)
    num_slots = max(coloring.values()) + 1
    print(f"Strategy: {strategy} -> Time slots needed: {num_slots}")


node_colors = [coloring[node] for node in G.nodes()]
pos = nx.spring_layout(G)

plt.figure(figsize=(8, 6))
nx.draw(
    G, pos, with_labels=True, node_color=node_colors,
    cmap=plt.cm.Set3, node_size=800, font_size=10

)
plt.axis('off')
plt.title("Exam Conflict Graph")
plt.show()


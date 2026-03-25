from sympy import *
k, T, C, L = symbols("k T C L")
# Индивидуальное задание Вариант 7 НАчальнаяя стоимость 70000 срок 8 лет проверяет Беликов, аналогичный вариант Беликов, так как остальные проверяющие уже разбились по парам.
#Изменено 25.03 12:57 под 5 Вариант в связи с заданием 7. Начальная стоимость 20000 срок 6 лет.
# 1-й способ индивидуальное задание
C_ost = 20000
Am_lst = []
C_ost_lst = []
for i in range(6):  # ВОПРОС:Что значит эта строка? Это цикл, который запускает расчет по годам (8 лет по исхожным данным задачи) и обеспечивает повторение расчета для каждого года
    Am = (C - L) / T
    C_ost -= Am.subs({C: 20000, T: 6, L: 0})
    Am_lst.append(round(Am.subs({C: 20000, T: 6, L: 0}), 2))
    C_ost_lst.append(round(C_ost, 2))
print("Am_lst: ", Am_lst)
print("C_ost_lst: ", C_ost_lst)
# 2-й способ индивидуальное задание
Aj = 0
C_ost = 20000
Am_lst_2 = []
C_ost_lst_2 = []
for i in range(6):
    Am = k * 1 / T * (C - Aj)
    C_ost -= Am.subs({C: 20000, T: 6, k: 2})
    Am_lst_2.append(
        round(Am.subs({C: 20000, T: 6, k: 2}), 2)
    )  # ВОПРОС: Что делает append(round? Эта строка сначала округляет значение переменной Am до двух знаков после запятой с помощью функции round(), а затем добавляет это округленное значение в конец списка Am_lst_2 с помощью метода append().
    Aj += Am
    C_ost_lst_2.append(round(C_ost, 2))
print("Am_lst_2: ", Am_lst_2)
print("C_ost_lst_2: ", C_ost_lst_2)
# Представление в таблице индивидуальное задание
import pandas as pd

Y = range(1, 7)
table1 = list(zip(Y, Am_lst, C_ost_lst))
table2 = list(zip(Y, Am_lst_2, C_ost_lst_2))
tframe = pd.DataFrame(
    table1, columns=["Y", "Am_lst", "C_ost_lst"]
)  # ВОПРОС: Что делает pd.DataFrame? Эта строка создает объект DataFrame из списка table1 с помощью функции pd.DataFrame().
tframe2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2", "C_ost_lst_2"])
print(tframe)
print(tframe2)
# контейнер визуализации индивидуальное задание
import numpy as np
import matplotlib.pyplot as plt

plt.figure()
plt.plot(tframe["Y"], tframe["C_ost_lst"], label="Am_lst")
plt.savefig("chart1.png")
plt.close()
plt.figure()  # ВОПРОС: Что делает plt.figure()? Эта строка создает новую фигуру (контейнер для графиков) с помощью функции plt.figure().
plt.plot(tframe2["Y"], tframe2["C_ost_lst_2"], label="Am_lst_2")
plt.savefig("chart2.png")
plt.close()
# круговая диаграмма по 1 способу индивидуальное задание
vals = Am_lst
labels = [str(x) for x in range(1, 7)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1)  # ВОПРОС: Почему называется explode? Этот параметр называется explode, потому что он определяет, насколько сильно каждый сектор диаграммы будет "выдвинут" от центра.
fig, ax = plt.subplots()
ax.pie(
    vals,
    explode=explode,
    labels=labels,
    autopct="%1.1f%%",
    shadow=True,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
    rotatelabels=True,
)
ax.axis("equal")
plt.savefig("chart3.png")
# круговая диаграмма по 2 способу индивидуальное задание
vals = Am_lst_2
labels = [str(x) for x in range(1, 7)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,
    explode=explode,
    labels=labels,
    autopct="%1.1f%%",
    shadow=True,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
    rotatelabels=True,
)
ax.axis(
    "equal"
)  # ВОПРОС: Что делает ax.axis("equal")? Эта строка устанавливает равные масштабы для осей x и y, чтобы диаграмма была круглой.
plt.savefig("chart4.png")
# гистограмма индивидуальное задание
table1 = list(zip(Y, Am_lst))
table2 = list(zip(Y, Am_lst_2))
tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"])
tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
plt.figure()
plt.bar(
    tfame["Y"], tfame["Am_lst"]
)  # ВОПРОС: Что делает plt.bar? Эта строка создает столбчатую диаграмму (гистограмму) с помощью функции plt.bar().
plt.savefig("chart5.png")
plt.close()
plt.figure()
plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
plt.savefig("chart6.png")
plt.close()

# ЛР3
# #Первое задание делал С Беликовым
# import os
# TSSSSSSSSSSSS=os.environ['TSSSSSSSSSSSS']
# print(TSSSSSSSSSSSS)

# S1_Belikov=os.environ['S1_Belikov']
# print(S1_Belikov)

# S2_Belikov=os.environ['S2_Belikov']
# print(S2_Belikov)

# S3_Belikov=os.environ['S3_Belikov']
# print(S3_Belikov)
# Второе задание  делал С Беликовым проверяет Беликов
# Итоги проверки второго задания:
# Оценка второго задания : 5, все работает корректно, графики отображаются правильно
# Третье задание выполнено
# Четвертое задание задано 7 вопросов.
# Беликов ОИ ответил на вопросы, передаю на оценку Дубенко. Оценка: 5, на все вопросы дан корректый ответ.?///
# Пятое задание выполнено
# Шестое задание. Реплика корректно связана с гитхабом. 
# Седьмое заданиие. Для изменений беру Вариант 5, изменения внесены. 

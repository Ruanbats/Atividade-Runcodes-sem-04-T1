#Entrada de dados
print("Digite um valor inteiro, respectivamente, para horas, minutos e segundos. E descubra quantos segundos se passram desde a última meia-noite até este horário.")
print("Hora:")
hora = int(input())
print("Minutos:")
minuto = int(input())
print("Segundos:")
segundo = int(input())

#Processamento
total_seg = (hora * 3600) + (minuto * 60) + segundo

#Saida de dados
print(f"Se passaram {total_seg} segundos desde a última meia-noite.")

frase = input('Digite uma frase').lower()

vogais = 'aeiouáàéíîôãõôâ'
count = 0

for i in frase:
  if i in vogais:
    count += 1

print(f'A frase digitata contém {count} vogais')

from Bio import SeqIO

input_file = "seq.fa"
output_file = "onyx_records.fa"

# Список для хранения найденных записей
onyx_records = []

# Читаем файл построчно
for record in SeqIO.parse(input_file, "fasta"):
    # Проверяем, содержится ли "onyx" в ID записи (приводим к нижнему регистру для надёжности)
    if "onyx" in record.id.lower():
        onyx_records.append(record)
        print(f"Найдена запись: {record.id}")

# Записываем отфильтрованные записи в новый файл
count = SeqIO.write(onyx_records, output_file, "fasta")

print(f"\nГотово! Сохранено {count} записей в файл {output_file}")

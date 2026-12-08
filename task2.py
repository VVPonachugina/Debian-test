from Bio import SeqIO

input_file = "seq.fa"

# Считываем ВСЕ записи в список (внимание: работает для файлов, которые помещаются в оперативную память)
records = list(SeqIO.parse(input_file, "fasta"))

# Сортируем список по длине последовательности (по возрастанию)
# key=lambda rec: len(rec.seq) означает "сортировать по длине атрибута seq"
records.sort(key=lambda rec: len(rec.seq))

# Самая короткая запись теперь первая в списке (индекс 0)
shortest_record = records[0]

print(f"ID самой короткой последовательности: {shortest_record.id}")
print(f"Её длина: {len(shortest_record.seq)} п.н. (нуклеотидов)")

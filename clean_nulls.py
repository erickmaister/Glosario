# clean_nulls.py
input_file = "seed_db.py"          # tu archivo original
output_file = "seed_db_clean.py"   # archivo limpio

with open(input_file, "rb") as f:
    data = f.read()

# eliminar bytes nulos (\x00)
clean_data = data.replace(b"\x00", b"")

with open(output_file, "wb") as f:
    f.write(clean_data)

print(f"Archivo limpio guardado como: {output_file}")

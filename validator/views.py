import csv
import re
from django.shortcuts import render
from .forms import UploadFileForm

EMAIL_REGEX = re.compile(r"[^@]+@[^@]+\.[^@]+")

def upload_file(request):
    errors = []
    success = None

    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            file = request.FILES['file']
            lines = file.read().decode('utf-8').splitlines()
            reader = csv.reader(lines, delimiter=',')

            for row_num, row in enumerate(reader, start=1):
                if len(row) != 5:
                    errors.append(f"Fila {row_num}: número incorrecto de columnas")
                    continue

                if not (row[0].isdigit() and 3 <= len(row[0]) <= 10):
                    errors.append(f"Fila {row_num}, Columna 1 inválida")

                if not EMAIL_REGEX.fullmatch(row[1]):
                    errors.append(f"Fila {row_num}, Columna 2 inválida")

                if row[2] not in ('CC', 'TI'):
                    errors.append(f"Fila {row_num}, Columna 3 inválida")

                try:
                    value = int(row[3])
                    if not 500000 <= value <= 1500000:
                        raise ValueError
                except ValueError:
                    errors.append(f"Fila {row_num}, Columna 4 inválida")

            if not errors:
                success = "Archivo TXT validado correctamente"

    else:
        form = UploadFileForm()

    return render(request, 'validator/upload.html', {
        'form': form,
        'errors': errors,
        'success': success
    })
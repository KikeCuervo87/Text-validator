from django import forms

class UploadFileForm(forms.Form):
    file = forms.FileField(label='Archivo TXT')

    def clean_file(self):
        file = self.cleaned_data['file']
        if not file.name.endswith('.txt'):
            raise forms.ValidationError("Solo se permiten archivos .txt")
        return file

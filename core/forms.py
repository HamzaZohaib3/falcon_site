from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=120,
        widget=forms.TextInput(attrs={"placeholder": "Your full name", "class": "field-input"}),
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={"placeholder": "you@company.com", "class": "field-input"})
    )
    phone = forms.CharField(
        max_length=30,
        required=False,
        widget=forms.TextInput(attrs={"placeholder": "+92 3xx xxxxxxx", "class": "field-input"}),
    )
    subject = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={"placeholder": "How can we help?", "class": "field-input"}),
    )
    message = forms.CharField(
        widget=forms.Textarea(
            attrs={"placeholder": "Tell us about your project...", "class": "field-input", "rows": 5}
        )
    )


class JobApplicationForm(forms.Form):
    full_name = forms.CharField(
        max_length=120, widget=forms.TextInput(attrs={"placeholder": "Full name", "class": "field-input"})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={"placeholder": "you@email.com", "class": "field-input"})
    )
    phone = forms.CharField(
        max_length=30, widget=forms.TextInput(attrs={"placeholder": "Phone number", "class": "field-input"})
    )
    position = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={"placeholder": "Position applying for", "class": "field-input"}),
    )
    portfolio_link = forms.URLField(
        required=False,
        widget=forms.URLInput(attrs={"placeholder": "LinkedIn / portfolio URL", "class": "field-input"}),
    )
    cover_note = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={"placeholder": "A few lines about yourself", "class": "field-input", "rows": 4}
        ),
    )
    resume = forms.FileField(required=True, widget=forms.ClearableFileInput(attrs={"class": "field-file"}))

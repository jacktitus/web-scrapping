
from django.shortcuts import render
import json
import os

def quote_list(request):
    # locate the quotes.json file
    file_path = os.path.join(os.path.dirname(__file__), '..', 'quotes.json')

    # read JSON data
    with open(file_path, 'r', encoding='utf-8') as f:
        quotes = json.load(f)

    # send data to template
    return render(request, 'quotes_app/quote_list.html', {'quotes': quotes})

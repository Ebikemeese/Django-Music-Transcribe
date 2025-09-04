from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import MusicXMLFile
from .music_xml.parser import transcribe_to_solfa
import xml.etree.ElementTree as ET

def index(request):
    if request.method == 'POST':
        music_xml_file = MusicXMLFile(file=request.FILES['file'], name=request.POST['name'])
        music_xml_file.save()
        tree = ET.parse(music_xml_file.file.path)
        root = tree.getroot()
        key_signature = root.find('.//key')
        treble, bass, soprano_solfa, alto_solfa, tenor_solfa, bass_solfa = transcribe_to_solfa(music_xml_file.file.path)
        music_xml_file.treble = ''.join(treble)
        music_xml_file.bass = ''.join(bass)
        music_xml_file.flattened_soprano_solfa = ''.join(soprano_solfa)
        music_xml_file.flattened_alto_solfa = ''.join(alto_solfa)
        music_xml_file.flattened_tenor_solfa = ''.join(tenor_solfa)
        music_xml_file.flattened_bass_solfa = ''.join(bass_solfa)
        music_xml_file.save()
        return redirect('solfa', pk=music_xml_file.pk)
    return render(request, 'index.html')

def solfa(request, pk):
    music_xml_file = MusicXMLFile.objects.get(pk=pk)
    return render(request, 'solfa.html', {
        'soprano_solfa': music_xml_file.flattened_soprano_solfa,
        'alto_solfa': music_xml_file.flattened_alto_solfa,
        'tenor_solfa': music_xml_file.flattened_tenor_solfa,
        'bass_solfa': music_xml_file.flattened_bass_solfa,
    })

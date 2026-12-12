# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd081', 'monsoon_lover', 'A', 'houseboat', 'മഴക്കാല യാത്രയിൽ മഴ പെയ്യുമോ?', [('A', 'wide', 'ബൈജൂ, മഴക്കാലത്ത് യാത്ര പോകുമ്പോൾ മഴ പെയ്യുമോ എന്ന് ആശങ്കയാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, കാലാവസ്ഥ മുൻകൂട്ടി അറിയാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ഐ എം ഡി പ്രവചനം നോക്കുക, വാട്സാപ്പിൽ ചോദിച്ചറിയുക.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് കൃത്യമായ വിവരം ഉറപ്പാക്കുക.')],
 'കാലാവസ്ഥ നോക്കുക\nവിവരങ്ങൾ ചോദിക്കുക', topics.CTAS['season'][1], theme='crm',
 cap_ml='മഴക്കാലത്ത് യാത്ര പോകുമ്പോൾ കാലാവസ്ഥ മുൻകൂട്ടി പരിശോധിക്കുക. ഐ എം ഡി പ്രവചനം നോക്കി വിവരം വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക. മഴക്കാല യാത്ര എങ്ങനെ പ്ലാൻ ചെയ്യാം?',
 cap_en='Check the weather forecast before your monsoon trip. Ask details on WhatsApp and confirm everything. How do you plan your rainy season trip?',
 cap_mg='Mazhakkalathu yathra pokumbol karavastha munkootti parisodhikkuka. IMD pravachanam nokki vivaram whatsappil chodichu manassilakkuka. Mazhakkalathu yathra engane plan cheyyam?')

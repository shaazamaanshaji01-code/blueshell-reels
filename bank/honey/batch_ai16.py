# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd081', 'surprise_planner', 'A', 'veranda', 'സർപ്രൈസ് പ്ലാൻ\nചെയ്യുമ്പോൾ ഈ\nകാര്യം അറിയാമോ?', [('A', 'wide', 'ബാലാ, ബോട്ടിൽ കേക്ക് കിട്ടുമെന്ന് കരുതിയോ?'), ('V', 'V', 'ശാന്തേ, ആരാണ് ഇത് ഒരുക്കുന്നത്?'), ('A', 'A', 'ഓപ്പറേറ്റർ തരുമോ എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ.')],
 'സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ബോട്ടിൽ സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ഇത് ഓപ്പറേറ്റർ തരുമോ എന്ന് ചോദിക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. ഇത്തരം കാര്യങ്ങൾ നേരത്തെ അറിയാമോ?',
 cap_en='Planning a surprise cake on the boat? Ask if the operator provides it. Get everything in writing on WhatsApp. Did you know about this before?',
 cap_mg='Bottil surprise cake plan cheyyunundo? Ithu operator tharumo ennu chodikkuka. WhatsAppil ezhuthi vangaan marakkathu. Ithokke munkooti ariyamo?')

duo('hnd084', 'anniversary_couple', 'A', 'canal', 'ശാന്തമായ വഴികൾ\nബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'സുനിലേ, തിരക്കില്ലാത്ത വഴികളിലൂടെ പോകണോ?'), ('V', 'V', 'പ്രിയേ, എല്ലാ റൂട്ടും ഒരുപോലെയാണോ?'), ('A', 'A', 'ശാന്തമായ വഴികൾ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ ഉറപ്പാക്കൂ.')],
 'ശാന്തമായ വഴികൾക്കായി\nമുൻകൂട്ടി സംസാരിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='യാത്രയിൽ ശാന്തമായ വഴികൾ കിട്ടുമോ? തിരക്കില്ലാത്ത റൂട്ടുകൾ ഏതൊക്കെയാണെന്ന് ചോദിക്കുക. വാട്സാപ്പിൽ സംസാരിച്ച് ഉറപ്പാക്കൂ. ഈ വിവരം നിങ്ങൾക്ക് ഉപകാരപ്പെട്ടോ?',
 cap_en='Will you get quiet routes on the boat? Ask which paths are less crowded. Confirm everything on WhatsApp. Was this information helpful to you?',
 cap_mg='Yathrayil shanthamaya vazhikal kittumo? Thirakkillatha rootukal ethokkeyanenru chodikkuka. WhatsAppil samsarichu urappakku. Ee vivaram ningalkku upakarappetto?')

# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld007', 'train_arrival', 'B', 'railway', 'ട്രെയിൻ ഇറങ്ങി നേരെ പോകാമോ?\nലഗ്ഗേജ് കൂടി പ്ലാൻ ചെയ്യണം.\nവിവരങ്ങൾ ചോദിച്ചറിയൂ.', [('A', 'wide', 'ദിനേശേ, റെയിൽവേ സ്റ്റേഷനിൽ എത്തി.'), ('V', 'V', 'ഷീബേ, നേരെ ബോട്ട് ജെട്ടിയിലേക്ക് പോകാം?'), ('A', 'A', 'ലഗ്ഗേജുകൾ എല്ലാം ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'എല്ലാം ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'ലഗ്ഗേജ് ക്രമീകരണം\nമുൻകൂട്ടി നോക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='റെയിൽവേ സ്റ്റേഷനിൽ എത്തുമ്പോൾ ലഗ്ഗേജുകൾ ശ്രദ്ധിക്കുക. ബോട്ട് യാത്രയ്ക്ക് മുൻപ് ഇവ പ്ലാൻ ചെയ്യേണ്ടതുണ്ട്. നിങ്ങൾ ട്രെയിനിലാണോ വരുന്നത്?',
 cap_en='Mind your luggage when arriving by train. Plan this before reaching the boat. Are you traveling by train?',
 cap_mg='Railway station-ൽ എത്തുമ്പോൾ luggage ശ്രദ്ധിക്കുക. Boat trip-ന് മുൻപ് ഇവ plan ചെയ്യേണ്ടതുണ്ട്. നിങ്ങൾ train-ിലാണോ വരുന്നത്?')

duo('pld008', 'nri_family', 'A', 'balcony', 'യാത്രയ്ക്ക് മുൻപ് ഒരു രാത്രി\nസ്റ്റേ പ്ലാൻ ചെയ്യുന്നത്\nഎങ്ങനെയാണെന്ന് അറിയാമോ?', [('A', 'wide', 'വിവേക്, വിദേശത്തു നിന്ന് വരുന്നവരാണ്.'), ('V', 'V', 'അമ്മൂ, നേരെ ബോട്ട് യാത്രയാണോ വേണ്ടത്?'), ('A', 'A', 'വരുന്ന ദിവസത്തിന് മുൻപ് ഒരു സ്റ്റേ നോക്കാം.'), ('V', 'wide', 'എല്ലാം വാട്ട്സാപ്പിൽ സംസാരിക്കാം.')],
 'സ്റ്റേ പ്ലാൻ\nമുൻകൂട്ടി ചെയ്യുക', topics.CTAS['plan'][0], theme='new',
 cap_ml='യാത്രയ്ക്ക് മുൻപോ ശേഷമോ ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യുന്നത് നന്നായിരിക്കും. ഇത് തിരക്കുകൾ ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Planning a night stay before or after the boat trip helps avoid rush. When is your next trip?',
 cap_mg='Trip-ന് മുൻപോ ശേഷമോ ഒരു night stay plan ചെയ്യുന്നത് നന്നായിരിക്കും. ഇത് rush ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ next trip എപ്പോഴാണ്?')

# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd250', 'elders_trip', 'A', 'jetty', 'പ്രായമായവർക്ക് ബോട്ടിലേക്ക് കയറാൻ\nബുദ്ധിമുട്ട് ഉണ്ടാകുമോ?', [('A', 'wide', 'അജ്മലേ, അമ്മച്ചിയെയും കൂട്ടി ആലപ്പുഴ വരാനാ പ്ലാൻ, ബോർഡിംഗ് എളുപ്പമാണോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള വിടവ് ചിലപ്പോൾ പ്രായമായവർക്ക് ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'അതിന് എന്തെങ്കിലും വഴിയുണ്ടോ?'), ('V', 'wide', 'കയറാൻ എളുപ്പമുള്ള പടികൾ ഉണ്ടോ എന്നും ബോർഡിംഗിന് സഹായം കിട്ടുമോ എന്നും ചോദിക്കണം.'), ('V', 'V', 'റൂമിലേക്കും ബാത്ത്റൂമിലേക്കും തടസ്സമില്ലാതെ നടക്കാൻ പറ്റുമോ എന്നും വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('A', 'wide', 'ശരിയാണ്, ഇത് മുൻകൂട്ടി ചോദിക്കുന്നത് നന്നായിരിക്കും.')],
 'പ്രായമായവരുടെ യാത്ര\nകൂടുതൽ സുരക്ഷിതമാക്കാം', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവർക്കൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ബോർഡിംഗ് സൗകര്യങ്ങൾ ചോദിച്ചറിയണം. കൂടുതൽ വിവരങ്ങൾക്ക് ഫാമിലി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Is boarding a houseboat easy for elders? Ask about steps and boarding assistance before you book your Alleppey trip. Comment FAMILY for details.',
 cap_mg='Elders-nu houseboat boarding easy aano? Steps-um boarding help-um undonn ariyan message ayacku. Kooduthal ariyan FAMILY ennu comment cheyyu.')

# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd416', 'joint_family', 'A', 'houseboat', 'വലിയ കുടുംബത്തിന് ബെഡ് റൂം ഓപ്ഷൻ?', [('A', 'wide', 'ബൈജൂ, ആറ് പേരാണ് കുടുംബം. ഒരേ ബോട്ടിൽ പോകാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ടിന്റെ ശേഷി വ്യത്യാസപ്പെടും. ആകെ എത്ര പേർക്ക് സ്ഥലമുണ്ട് എന്ന് ചോദിക്കുക.'), ('A', 'A', 'ബെഡ് റൂമുകളുടെ എണ്ണം മതിയാകുമോ?'), ('V', 'wide', 'ഓരോക്കും വ്യത്യാസപ്പെടും. ബെഡ് റൂമുകളുടെ എണ്ണത്തിന് പകരം സെപറേറ്റ് കോട്ടേജ് പോലെ കിടക്കാനാകുമോ എന്ന് ചോദിക്കുക.'), ('V', 'V', 'ഇത് വാട്സാപ്പിൽ എഴുതിയെടുക്കുക. അങ്ങനെ സമാധാനം കിട്ടും.'), ('A', 'wide', 'അതെ, എല്ലാവർക്കും സൗകര്യവേണം. അങ്ങനെ തന്നെ ചെയ്യട്ടെ.')],
 'ശേഷി വ്യത്യാസം\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='വലിയ കുടുംബങ്ങൾക്ക് ബോട്ടിന്റെ ശേഷി ഒരുപാട് വ്യത്യാസപ്പെടും. ആകെ എത്ര പേർക്ക് സ്ഥലമുണ്ട് എന്ന് മുന്നേ ചോദിക്കുക. നിങ്ങളുടെ കുടുംബം എത്ര പേർ?',
 cap_en='Boat capacity varies for large families. Ask in advance how many people can fit comfortably. How many are in your family?',
 cap_mg='Valiya kuthumbakku boat capacity variyasam. Akka ethra peru ku sthalam unda? Munnpu chodi. Nijangude kuthumbam ethra peru?')

duo('fmd417', 'elders_trip', 'A', 'homestay', 'പ്രായമായവർക്ക് ടോയ്ലറ്റ് ആക്സസ്?', [('A', 'wide', 'ജോമോനേ, അമ്മൂമ്മയോടൊപ്പം പോകാൻ വേണം. ടോയ്ലറ്റ് ആക്സസ് എങ്ങനെ?'), ('V', 'V', 'ടീനേ, ബോട്ടിലെ ടോയ്ലറ്റ് ആക്സസ് വ്യത്യാസപ്പെടും. കയറാൻ എളുപ്പമാണോ എന്ന് ചോദിക്കുക.'), ('A', 'A', 'നിരന്തരം ഉപയോഗിക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പ്രായമായവർക്ക് അനുയോജ്യമായ എയ്ഡുകൾ ഉണ്ടോ എന്ന് ബോട്ട് ഉടമയോട് ചോദിക്കുക.'), ('V', 'V', 'ഇത് വാട്സാപ്പിൽ എഴുതിയെടുക്കുക. സമാധാനത്തോടെ യാത്ര ചെയ്യാം.'), ('A', 'wide', 'അതെ, അമ്മൂമ്മയുടെ സൗകര്യം വേണം. അങ്ങനെ തന്നെ ചോദിക്കട്ടെ.')],
 'ടോയ്ലറ്റ് ആക്സസ്\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവർക്ക് ബോട്ടിലെ സൗകര്യങ്ങൾ അനുയോജ്യമാണോ എന്ന് മുന്നേ ചോദിക്കുക. ടോയ്ലറ്റ് ആക്സസ് എളുപ്പമാണോ എന്ന് അറിയുക. നിങ്ങളുടെ യാത്രാ കൂട്ടുകാരെ ഇത് അറിയിക്കൂ.',
 cap_en='Ask in advance if boat facilities are suitable for elderly. Check if toilet access is easy. Share this with your travel partners.',
 cap_mg='Pramayavarkku boatil soukaryangal anujoyogamo? Munnpu chodi. Toilet access easy aano? Travel partners ku idu share cheyyu.')


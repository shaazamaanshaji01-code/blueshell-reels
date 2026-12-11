# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld050', 'out_of_state', 'A', 'balcony', 'പുറത്തുനിന്ന് വരുമ്പോൾ യാത്രാ പ്ലാൻ', [('A', 'wide', 'വിവേക്, മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്നും വരുമ്പോൾ.'), ('V', 'V', 'അമ്മൂ, യാത്രാ പ്ലാൻ എങ്ങനെ തയ്യാറാക്കണം?'), ('A', 'A', 'ലഗ്ഗേജും മറ്റ് കാര്യങ്ങളും നോക്കണം.'), ('V', 'wide', 'മുൻകൂട്ടി പ്ലാൻ ചെയ്ത് യാത്ര ചെയ്യുക.')],
 'യാത്രയ്ക്ക് മുൻപ്\nഎല്ലാം പ്ലാൻ ചെയ്യുക', topics.CTAS['plan'][0], theme='faq',
 cap_ml='പുറത്തുനിന്ന് വരുമ്പോൾ യാത്രാ പ്ലാൻ എങ്ങനെ തയ്യാറാക്കണമെന്ന് നോക്കാം. ലഗ്ഗേജും മറ്റ് കാര്യങ്ങളും മുൻകൂട്ടി കരുതുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='How to plan your trip when coming from outside the state. Take care of luggage and other needs in advance. Share this with others.',
 cap_mg='പുറത്തുനിന്ന് വരുമ്പോൾ യാത്രാ പ്ലാൻ ചെയ്യേണ്ടത് എങ്ങനെയെന്ന് നോക്കുക. ലഗ്ഗേജും കാര്യങ്ങളും നോക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് ഷെയർ ചെയ്യൂ.')

duo('pld051', 'multi_day_kerala', 'B', 'veranda', 'ഒരു രാത്രി സ്റ്റേ ആവശ്യമാണോ?', [('A', 'wide', 'ബാലാ, യാത്രയ്ക്ക് മുൻപ് ഒരു രാത്രി സ്റ്റേ വേണോ?'), ('V', 'V', 'ശാന്തേ, ക്ഷീണം മാറ്റാൻ ഇത് സഹായിക്കുമോ?'), ('A', 'A', 'സമയം അനുസരിച്ച് പ്ലാൻ മാറ്റാം.'), ('V', 'wide', 'ആവശ്യമായ വിവരങ്ങൾ ചോദിക്കുക.')],
 'യാത്രയ്ക്ക് മുൻപ്\nഒരു രാത്രി വിശ്രമം', topics.CTAS['plan'][0], theme='new',
 cap_ml='യാത്രയ്ക്ക് മുൻപ് ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? ക്ഷീണം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വീഡിയോ യാത്ര പോകുന്നവർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Do you know how to plan an overnight stay before your trip? This helps avoid travel fatigue. Send this video to fellow travelers.',
 cap_mg='യാത്രയ്ക്ക് മുൻപ് ഒരു രാത്രി സ്റ്റേ പ്ലാൻ ചെയ്യുന്നത് എങ്ങനെയെന്ന് നോക്കുക. ഇത് യാത്ര എളുപ്പമാക്കും. ഈ വീഡിയോ യാത്ര ചെയ്യുന്നവർക്ക് അയച്ചുകൊടുക്കൂ.')

duo('pld053', 'nri_family', 'A', 'homestay', 'ബോട്ട് യാത്രയിൽ എസി സമയം അറിയാമോ?', [('A', 'wide', 'ജോമോനേ, എസി എപ്പോഴാണ് ലഭിക്കുന്നത്?'), ('V', 'V', 'ടീനേ, ഇത് എല്ലാവർക്കും അറിയാമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും സമയം വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'എസി സമയം\nഎഴുതി വാങ്ങുക', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ബോട്ട് യാത്രയിൽ എസി സമയം എപ്പോഴാണെന്ന് ചോദിച്ചറിയുക. ഓരോ ബോട്ടിനും ഇത് മാറാറുണ്ട്. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Know when AC hours are available on the boat. This varies by boat. Send this video to your friend planning a trip.',
 cap_mg='ബോട്ട് യാത്രയിൽ എസി സമയം എപ്പോഴാണെന്ന് ചോദിക്കുക. ഇത് ഓരോ ബോട്ടിനും മാറും. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.')


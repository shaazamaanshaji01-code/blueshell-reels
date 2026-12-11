# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd010', 'burned_before', 'A', 'canal', 'കഴിഞ്ഞ തവണ യാത്ര പാളിപ്പോയതാണോ?', [('A', 'wide', 'സുനിലേ, വാഗ്ദാനങ്ങൾ പലതും പാലിക്കപ്പെടാറില്ല.'), ('V', 'V', 'പ്രിയേ, ഇനി അത് ആവർത്തിക്കാതിരിക്കാൻ എന്ത് ചെയ്യണം?'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാട്സാപ്പിൽ വാങ്ങുക.'), ('V', 'wide', 'വാക്കുകൾക്ക് വിലയില്ല, രേഖകളാണ് പ്രധാനം.')],
 'എഴുതി വാങ്ങുക\nസമാധാനത്തോടെ യാത്ര ചെയ്യുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='കഴിഞ്ഞ യാത്രകളിൽ നിരാശ ഉണ്ടായോ? ഇനി അത്തരം പ്രശ്നങ്ങൾ ഉണ്ടാകാതിരിക്കാൻ മുൻകൂട്ടി കാര്യങ്ങൾ ചോദിച്ചു മനസിലാക്കുക. ഇത്തരം അനുഭവങ്ങൾ ഉണ്ടായിട്ടുണ്ടോ?',
 cap_en='Got disappointed in past trips? Clear everything in advance to avoid issues. Have you had similar experiences?',
 cap_mg='മുൻപത്തെ യാത്രകളിൽ പ്രശ്നങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? കാര്യങ്ങൾ കൃത്യമായി ചോദിച്ചു മനസിലാക്കാം. നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കാമോ?')

duo('ckd011', 'big_group_booking', 'B', 'veranda', 'കൂട്ടമായി യാത്ര പോകുമ്പോൾ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ബാലാ, ആളുകൾ കൂടുമ്പോൾ പല പ്രശ്നങ്ങളും വരാം.'), ('V', 'V', 'ശാന്തേ, എങ്ങനെ ഇത് പരിഹരിക്കാം?'), ('A', 'A', 'മുറികളുടെ എണ്ണവും ആൾക്കാരുടെ പരിധിയും ചോദിക്കണം.'), ('V', 'wide', 'അധിക വ്യക്തികൾക്ക് ഉള്ള നിയമങ്ങൾ മുൻകൂട്ടി അറിയുക.')],
 'ആളുകളുടെ കണക്ക്\nകൃത്യമായി പറയുക', topics.CTAS['check'][0], theme='new',
 cap_ml='വലിയ ഗ്രൂപ്പായി യാത്ര പോകുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. എല്ലാവർക്കും സൗകര്യപ്രദമായ രീതിയിൽ പ്ലാൻ ചെയ്യാം. ഗ്രൂപ്പ് യാത്രകൾ ഇഷ്ടപ്പെടുന്നവർ ആരെല്ലാമാണ്?',
 cap_en='Things to know when traveling in a large group. Plan comfortably for everyone. Who loves group trips here?',
 cap_mg='കൂട്ടമായി യാത്ര പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. എല്ലാവരും ഒപ്പമുള്ള യാത്രകൾ എങ്ങനെയുണ്ട്? നിങ്ങളുടെ കൂട്ടുകാരെ ടാഗ് ചെയ്യൂ.')

duo('ckd013', 'first_booking', 'B', 'balcony', 'ബോർഡിംഗ് പോയിന്റ് മാറി പോകാറുണ്ടോ?', [('A', 'wide', 'വിവേക്, സ്ഥലം കൃത്യമായി അറിയാതെ യാത്ര തുടങ്ങരുത്.'), ('V', 'V', 'അമ്മൂ, എങ്ങനെ ശരിയായ സ്ഥലം കണ്ടെത്തും?'), ('A', 'A', 'കൃത്യമായ ബോർഡിംഗ് പോയിന്റും നമ്പറും ചോദിക്കുക.'), ('V', 'wide', 'യാത്രയുടെ അന്ന് വിളിക്കാൻ ഒരാൾ ഉണ്ടായിരിക്കണം.')],
 'സ്ഥലം ചോദിച്ചറിയൂ\nസമയം തെറ്റാതെ എത്തൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ബോർഡിംഗ് പോയിന്റ് സംബന്ധിച്ച് പലർക്കും സംശയങ്ങൾ ഉണ്ടാകാറുണ്ട്. കൃത്യമായ സ്ഥലം മുൻകൂട്ടി ചോദിച്ചു മനസിലാക്കുക. ഇത്തരം പ്രശ്നങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?',
 cap_en='Many have doubts regarding the boarding point. Clear the exact location in advance. Have you faced such issues?',
 cap_mg='ബോർഡിംഗ് പോയിന്റ് എവിടെയാണെന്ന് ഉറപ്പുവരുത്തുക. യാത്രയുടെ അന്ന് ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.')

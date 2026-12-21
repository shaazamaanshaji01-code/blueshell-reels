# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd321', 'kids_small', 'A', 'home', 'ഈ വീഡിയോ\nഫാമിലി ഗ്രൂപ്പിലേക്ക് അയക്കൂ', [('A', 'wide', 'അരുണേ, കുട്ടികളുമായി ഹൗസ്ബോട്ട് പോകുമ്പോൾ മുകളിലത്തെ ഡെക്കിൽ കയറാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, കയറാം, പക്ഷെ കുട്ടികളെ ഒരു നിമിഷം പോലും തനിച്ച് വിടരുത്.'), ('A', 'A', 'അവിടെ സേഫ്റ്റി ഗ്രില്ലുകൾ ഉണ്ടാവില്ലേ?'), ('V', 'wide', 'ഉണ്ടാവാം, എങ്കിലും വെള്ളത്തിന്റെ അരികിലും ഡെക്കിലും മുതിർന്നവർ കൂടെ വേണം.'), ('V', 'V', 'ബോട്ട് ഓടുമ്പോൾ കുട്ടികൾ ഓടി നടക്കാതെ ശ്രദ്ധിക്കുന്നത് അപകടം ഒഴിവാക്കും.'), ('A', 'wide', 'ശരിയാണ്, ഈ കാര്യം ഗ്രൂപ്പിൽ എല്ലാവരോടും പറയാം.')],
 'ഈ വിവരം\nകുടുംബത്തിന് അയക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='കുട്ടികളുമായി ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്ര പോകുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. കുട്ടികളുടെ സുരക്ഷയ്ക്കായി ഈ വീഡിയോ നിങ്ങളുടെ ഫാമിലി ഗ്രൂപ്പിലേക്ക് അയക്കൂ.',
 cap_en='Safety first when traveling with kids on an Alleppey houseboat. Never leave them unattended on the decks. Send this video to your family group now.',
 cap_mg='Kuttikalumayi houseboat trip pookunnavar ee karyangal sradhikkuka. Upper deck-il kuttikale thanichu vidaruthu. Ee video ningalude family-kk ayachu kodukkumo?')

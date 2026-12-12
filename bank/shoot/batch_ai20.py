# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd096', 'content_creator', 'B', 'canal', 'കണ്ടന്റ് ഷൂട്ടിന് അനുമതി ചോദിച്ചോ?', [('A', 'wide', 'സുനിലേ, ബോட்டில் വെച്ച് ഷൂട്ട് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, അനുമതി വേണം എന്ന് അറിയാമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി അനുമതി ചോദിക്കൂ.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങി സൂക്ഷിക്കൂ.')],
 'അനുമതി വാങ്ങി\nമാത്രം ഷൂട്ട് ചെയ്യുക', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='കണ്ടന്റ് ഷൂട്ടുകൾക്കായി ബോട്ട് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി അനുമതി ചോദിക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always ask permission from the boat operator in advance for content shoots and get it in writing. Send this to a creator friend.',
 cap_mg='Content shootukalkayi boat operatorod munkooti anumathi chodikkuka. Whatsappil ezhuthi vangi urappakkuka.')

duo('shd097', 'family_photos', 'A', 'classroom', 'ഫാമിലി ഫോട്ടോക്ക് ഡെക്ക് സുരക്ഷിതമാണോ?', [('A', 'wide', 'ആദർശേ, കുട്ടികൾ ഡെക്കിൽ ഓടി നടക്കാറുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, സുരക്ഷ ഉറപ്പാക്കാൻ എന്താണ് വഴി?'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് നോക്കൂ.'), ('V', 'wide', 'യാത്രയിൽ സുരക്ഷയ്ക്ക് മുൻഗണന നൽകുക.')],
 'സുരക്ഷയാണ്\nഎല്ലാവരേക്കാളും പ്രധാനം', topics.CTAS['shoot'][0], theme='new',
 cap_ml='ഫാമിലി ഫോട്ടോ എടുക്കുമ്പോൾ ഡെക്കിന്റെ സുരക്ഷ ഉറപ്പാക്കുക. കുട്ടികളെ പ്രത്യേകം ശ്രദ്ധിക്കുക. നിങ്ങളുടെ അടുത്ത ഫാമിലി ട്രിപ്പിൽ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Ensure deck safety when taking family photos and watch the kids closely. Do you keep this in mind on family trips?',
 cap_mg='Family photo edukkumbol deckinte suraksha urappakkuka. Kuttikale prathyekam shradhikkuka.')

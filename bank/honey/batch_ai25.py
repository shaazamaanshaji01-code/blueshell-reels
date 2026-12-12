# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd127', 'newly_married', 'B', 'houseboat', 'ഹണിമൂൺ യാത്രയിൽ തനിച്ചൊരു ബോട്ട്\nകിട്ടുമെന്ന് കരുതിയോ?\nഅതെങ്ങനെ അറിയാം?', [('A', 'wide', 'ബൈജൂ, രണ്ട് പേർക്ക് മാത്രം ബോട്ട് കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, വേറെ ആളുകൾ കൂടെ ഉണ്ടാകുമോ?'), ('A', 'A', 'മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കൂ.'), ('V', 'wide', 'വ്യക്തിഗത ബോട്ടാണോ എന്ന് ഉറപ്പാക്കുക.')],
 'സ്വകാര്യത വേണമെങ്കിൽ\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയ്ക്ക് പോകുമ്പോൾ ബോട്ടിൽ വേറെ ആളുകൾ ഉണ്ടാകുമോ എന്ന് സംശയമുണ്ടോ? ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് തന്നെ വാട്സാപ്പിൽ ചോദിച്ചു വ്യക്തമാക്കുക. സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Worried about privacy on your honeymoon boat trip? Always ask the operator in advance on WhatsApp. Send this to someone who needs to know.',
 cap_mg='Honeymoon yathrakku pokumbol boatil vera alukal undakum ennu samshayam undo? Book cheyyunnumunpu thanne WhatsAppil chodichu vyakthamakkukuka. Send this to a friend.')

duo('hnd132', 'surprise_planner', 'A', 'hotellobby', 'സ്പെഷ്യൽ അലങ്കാരം\nബോട്ടിൽ കിട്ടുമോ?\nശ്രദ്ധിക്കൂ.', [('A', 'wide', 'ജെയ്സൺ, മുറി മനോഹരമായി ഒരുക്കണം.'), ('V', 'V', 'നീതൂ, അത് ചെയ്യാൻ പറ്റുമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ചു നോക്കൂ.'), ('V', 'wide', 'ലഭ്യത മുൻകൂട്ടി അറിയുക.')],
 'അലങ്കാരങ്ങൾക്കായി\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['honey'][0], theme='new',
 cap_ml='ബോട്ടിൽ പ്രത്യേക അലങ്കാരങ്ങൾ ലഭിക്കുമോ എന്ന് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Check with the operator in advance if special room decorations are available on your boat.',
 cap_mg='Boatil prathyeka alankarangal labhikkumo ennu book cheyyunnumunpu chodichu manassilakkuka.')


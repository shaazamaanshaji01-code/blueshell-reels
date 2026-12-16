# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd254', 'summer_holiday', 'A', 'houseboat', 'ഗൾഫ് സ്കൂൾ ഹോളിഡേയ്സിൽ\nനാട്ടിൽ വരുമ്പോൾ', [('A', 'wide', 'ബൈജൂ, കുട്ടികളുടെ അവധിക്ക് ആലപ്പുഴ പോയാലോ എന്ന് നോക്കുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഫാമിലി ആയി വരുമ്പോൾ കുട്ടികളുടെ സുരക്ഷ പ്രധാനം.'), ('A', 'A', 'ബോട്ടിൽ ലൈഫ് ജാക്കറ്റ് ഒക്കെ കിട്ടുമോ?'), ('V', 'wide', 'കുട്ടികൾക്ക് ചേരുന്ന ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'മുകളിലെ തട്ടിലും സൈഡിലും കുട്ടികളെ തനിയെ വിടരുത്.'), ('A', 'wide', 'ഈ വിവരം എന്റെ ഫാമിലി ഗ്രൂപ്പിലേക്ക് അയക്കാം.')],
 'ഈ വീഡിയോ നാട്ടിൽ വരാൻ\nഇരിക്കുന്നവർക്ക് അയക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഗൾഫ് അവധിക്ക് നാട്ടിൽ വരുമ്പോൾ കുടുംബത്തോടൊപ്പം ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? കുട്ടികൾക്കായി ചെറിയ ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പുവരുത്തുക. മുകൾ തട്ടിലും വശങ്ങളിലും കുട്ടികളെ എപ്പോഴും ശ്രദ്ധിക്കണം. ഈ വിവരം പ്രവാസികളായ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a family houseboat trip during Gulf school holidays? Ensure life jackets for kids are available on the boat. Always supervise children on the upper deck and edges. Send this to your friends in the Gulf.',
 cap_mg='Gulf avadhikku nattil varumpol family-othu houseboat yathra plan cheyyunnundo? Kuttikalkkayi cheriya life jackets undennu urappuvaruthuka. Mukal thattilum vashangalilum kuttikale eppozhum shraddhikkanam. Ee vivaram pravasiyaya suhirthukkalkku ayachu kodukkoo.')

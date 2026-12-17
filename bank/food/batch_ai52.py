# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt244', 'seafood_lover', 'B', 'sunset', '3 കാര്യം: ഫുഡ് ചോദിക്കാൻ ഇത് ചെയ്യുക', [('A', 'wide', 'ലിജോ, ഹൗസ്ബോട്ട് ഫുഡ് തിരഞ്ഞെടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'രശ്മീ, മൂന്ന് കാര്യങ്ങൾ പ്രധാനമായും ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'ഏതൊക്കെ നേരം ഭക്ഷണം ഉണ്ട്, വെജ് ആണോ, പ്രത്യേക വിഭവം കിട്ടുമോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'ഇതെല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.'), ('A', 'wide', 'ഈ വിവരം എന്റെ സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'ഫുഡ് വിശേഷങ്ങൾ\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ടിലെ ഭക്ഷണത്തെക്കുറിച്ച് അറിയേണ്ട പ്രധാന കാര്യങ്ങൾ. ഈ റീൽ കേരള യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things to know about houseboat food. Send this reel to your friend planning a trip.',
 cap_mg='Houseboat food details ariyane. ee reel trip plan cheyyunna koottukaranu ayachu kodukku.')


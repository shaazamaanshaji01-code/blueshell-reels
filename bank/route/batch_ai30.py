# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd121', 'lake_vs_canal', 'B', 'canal', 'Vembanad lake vs village canals', [('A', 'wide', 'സുനിലേ, വലിയ കായലും തോടുകളും ഒരേപോലെ കാണാമോ?'), ('V', 'V', 'പ്രിയേ, ഇത് ബോട്ടിന്റെ വലുപ്പത്തെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'ചെറിയ തോടുകളിൽ വലിയ ബോട്ടുകൾ കയറില്ല.'), ('V', 'wide', 'ഏതൊക്കെ ഭാഗങ്ങൾ കാണാൻ കിട്ടും എന്ന് ചോദിക്കുക.')],
 'വലിയ കായലും തോടും\nവ്യത്യാസം അറിയുക', topics.CTAS['route'][0], theme='new',
 cap_ml='വെമ്പനാട് കായലും ചെറിയ തോടുകളും കാണാൻ ആഗ്രഹമുണ്ടോ? ബോട്ടിന്റെ വലുപ്പം അനുസരിച്ച് റൂട്ട് മാറും.',
 cap_en='Want to see both Vembanad lake and narrow canals? Route depends on the size of the boat.',
 cap_mg='Vembanad kayalum cheriya thodukalum kaanan aagrahamundo? Boat-inte valuppam anusarichu route maarum.')

duo('rtd123', 'lake_vs_canal', 'B', 'veranda', 'വലിയ കായലും തോടും കാണാൻ ആഗ്രഹമുണ്ടോ?', [('A', 'wide', 'ബാലാ, വലിയ കായലും ചെറിയ തോടുകളും ഒരേ യാത്രയിൽ കാണാമോ?'), ('V', 'V', 'ശാന്തേ, ഇത് ബോട്ടിന്റെ യാത്രാ സമയത്തെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'സമയം കൂടുതൽ ഉണ്ടെങ്കിൽ മാത്രമേ രണ്ടും കാണാൻ കഴിയൂ.'), ('V', 'wide', 'റൂട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ ഇത് ചോദിക്കുക.')],
 'ഈ കൂട്ടുകാരന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='വലിയ കായലും ചെറിയ തോടുകളും ഒരുപോലെ കാണാൻ ആഗ്രഹിക്കുന്നവർ ഈ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want to see both big lakes and small canals? Send this reel to someone planning a trip.',
 cap_mg='Valiya kayalum cheriya thodukalum orupole kaanan agrahikkunnavar ee koottukaran anachu kodukku.')


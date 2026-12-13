# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtt135', 'lake_vs_canal', 'A', 'homestay', 'വെമ്പനാട് കായലും വില്ലേജ് തോടുകളും.', [('A', 'wide', 'ജോമോനേ, വെമ്പനാട് കായലാണോ ചെറിയ തോടുകളാണോ കൂടുതൽ കാണാൻ ആഗ്രഹിക്കുന്നത്?'), ('V', 'V', 'ടീനേ, രണ്ടും കാണുന്ന രീതിയിൽ റൂട്ട് ക്രമീകരിക്കാൻ സാധിക്കും.'), ('A', 'A', 'ഏതൊക്കെ മേഖലകളിലൂടെയാണ് ബോട്ട് പോകുന്നതെന്ന് ചോദിക്കുക.'), ('V', 'wide', 'ലഭിക്കുന്ന വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'വലിയ കായലും തോടും\nറൂട്ട് ചോദിക്കുക', topics.CTAS['route'][0], theme='tip',
 cap_ml='ഇത് നിങ്ങളുടെ സുഹൃത്ത് അലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ അയച്ചുകൊടുക്കൂ. വലിയ വെമ്പനാട് കായലും ഇടുങ്ങിയ തോടുകളും ഒരുപോലെ കാണാൻ റൂട്ട് എങ്ങനെയാണെന്ന് ചോദിച്ചു മനസ്സിലാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Send this to your friend who is planning an Alleppey trip. It will help them ask the right questions about the lake and canal routes.',
 cap_mg='Ithu ningalude koottukaaran alappuzha trip plan cheyyumpol ayachukodukoo. Valiya vembanad kayalum idungiya thodukalum orupole kaanan route enganeyaanu ennu chothichu manassilakkan ithu sahayamakkum.')


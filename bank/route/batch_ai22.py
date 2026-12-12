# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd097', 'lake_vs_canal', 'A', 'canal', 'വെമ്പനാട് കായലും തോടുകളും കാണാമോ?', [('A', 'wide', 'സുനിലേ, രണ്ടും കാണാൻ സാധിക്കുമോ എന്ന സംശയമുണ്ട്.'), ('V', 'V', 'പ്രിയേ, അത് ട്രിപ്പിന്റെ നീളം അനുസരിച്ചിരിക്കും.'), ('A', 'A', 'ഏതൊക്കെ ഭാഗങ്ങൾ കവർ ചെയ്യുമെന്ന് ചോദിക്കണം.'), ('V', 'wide', 'കൃത്യമായ റൂട്ട് എഴുതി വാങ്ങുക.')],
 'വിവരങ്ങൾ ചോദിക്കുക\nഎഴുതി വാങ്ങുക', topics.CTAS['route'][0], theme='new',
 cap_ml='വെമ്പനാട് കായലും ചെറിയ തോടുകളും ഒരേ യാത്രയിൽ കാണാൻ പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ട് ശ്രദ്ധിക്കണം. യാത്രയ്ക്ക് മുൻപ് തന്നെ ഇത് ചോദിച്ചു ഉറപ്പാക്കുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning to explore both Vembanad lake and narrow canals? Check the route details in advance. Share this useful information with someone who needs it.',
 cap_mg='വെമ്പനാട് കായലും ചെറിയ തോടുകളും ഒരേ യാത്രയിൽ കാണാൻ പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ട് ശ്രദ്ധിക്കണം. യാത്രയ്ക്ക് മുൻപ് തന്നെ ഇത് ചോദിച്ചു ഉറപ്പാക്കുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')

# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd077', 'first_timer_route', 'B', 'houseboat', 'റൂട്ട് ഫിക്സ്ഡ് ആണെന്ന് കരുതുന്നുവോ?', [('A', 'wide', 'ബൈജൂ, എല്ലാ ദിവസവും ഒരേ വഴിയിലാണോ ബോട്ട്?'), ('V', 'V', 'ലക്ഷ്മീ, അങ്ങനെയാണെന്ന് കരുതുന്നവർ ഏറെയാണ്.'), ('A', 'A', 'എന്നാൽ സീസണും നിയമങ്ങളും അനുസരിച്ച് ഇത് മാറാം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുമ്പ് റൂട്ട് എഴുതി വാങ്ങുക.')],
 'റൂട്ട് മാറാം\nശ്രദ്ധിക്കുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='റൂട്ടുകൾ മാറാൻ പല കാരണങ്ങളുണ്ട്. അതിനാൽ വാട്സാപ്പിൽ റൂട്ട് ചോദിച്ച് ഉറപ്പാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Routes can change based on rules and season. Always confirm on WhatsApp. Send this to someone who needs it.',
 cap_mg='Routes maaruvan pala kaaranangalundu. Athunaal WhatsAppil route chodichu urappakkuka. Send this to someone who needs it.')

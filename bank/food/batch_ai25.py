# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd126', 'veg_family', 'B', 'homestay', 'വെജ് ചോദിച്ചില്ലെങ്കിൽ വിഷമിക്കില്ലേ?', [('A', 'wide', 'ജോമോനേ, വെജ് മാത്രം കഴിക്കുന്ന കുടുംബത്തിന് ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ടീനേ, മെനു ചോദിക്കാൻ വിട്ടുപോയാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'വെജ് നോൺ വെജ് വിഭവങ്ങൾ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'വെജ് മെനു\nഎഴുതി വാങ്ങൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബങ്ങൾ യാത്ര പോകുമ്പോൾ മെനുവിനെക്കുറിച്ച് മുൻകൂട്ടി ചോദിച്ചറിയണം. വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് എപ്പോഴും നല്ലതാണ്. ഈ ടിപ്പ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Veg families must confirm the exact menu in writing before the trip. Send this to someone who needs it.',
 cap_mg='Veg family yathrakku pokumbol menu munkootti chodhichariyanam. Whatsappil ezhuthi vangukal. Ithu frindsinu send cheyyoo?')

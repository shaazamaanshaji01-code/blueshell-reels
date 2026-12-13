# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd119', 'lake_vs_canal', 'B', 'canal', 'മഴക്കാലത്ത് റൂട്ട് പൂർണ്ണമായും മാറാം.', [('A', 'wide', 'സുനിലേ, മഴക്കാലത്ത് ബോട്ട് ഒരേ വഴിയിലാണോ പോകുന്നത്?'), ('V', 'V', 'പ്രിയേ, ജലനിരപ്പ് അനുസരിച്ച് റൂട്ട് മാറ്റാറുണ്ട്.'), ('A', 'A', 'സുരക്ഷിതമായ വഴികളിലൂടെയാണ് യാത്ര.'), ('V', 'wide', 'പോകുന്ന സ്ഥലങ്ങളെക്കുറിച്ച് ചോദിക്കുക.')],
 'മഴക്കാല യാത്രാ റൂട്ട്\nമുൻകൂട്ടി അറിയുക', topics.CTAS['route'][0], theme='new',
 cap_ml='മഴക്കാലത്ത് ആലപ്പുഴ ഹൗസ് ബോട്ട് റൂട്ട് മാറാൻ സാധ്യതയുണ്ട്. ജലനിരപ്പ് അനുസരിച്ചാണ് ഇത് തീരുമാനിക്കുന്നത്. യാത്രയ്ക്ക് മുൻപ് റൂട്ട് ഏതാണെന്ന് വാട്സാപ്പിൽ ചോദിക്കുക.',
 cap_en='Monsoon seasons can change the houseboat route in Alleppey. Operators adjust the path based on water levels. Always check with them on WhatsApp.',
 cap_mg='Mazhakalathu Alleppey houseboat route maran sadhyathayundu. Water level anusarichaanu ithu theerumanikkunnathu. Munpute chodhichu manassilakkuka.')


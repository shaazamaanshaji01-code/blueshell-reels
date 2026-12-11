# route: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd017', 'first_timer_route', 'B', 'jetty', 'ബോട്ട് എവിടെ പോകും?', [('A', 'wide', 'അജ്മലേ, എനിക്ക് റൂട്ട് ഫിക്സ്ഡാണെന്ന് തോന്നി.'), ('V', 'V', 'ഫാത്തിമാ, അല്ലേ, ഓരോ ദിവസവും അത് മാറാം.'), ('A', 'A', 'മഴയോ ബോട്ട് റേസ് ദിവസമോ ആയാൽ വഴി മാറും.'), ('V', 'wide', 'തിരികെ വരാൻ മതിയായ സമയം ചോദിക്കൂ.')],
 'റൂട്ട് മാറാം\nസമയം ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ആൽപ്പുഴയിലെ റൂട്ടുകൾ ഫിക്സഡല്ല. മണ്സൂണിലോ ബോട്ട് റേസ് ദിവസങ്ങളിലോ വഴി മാറാൻ സാധ്യതയുണ്ട്. നിങ്ങളുടെ ട്രിപ്പിന് മുമ്പ് ഏത് ഭാഗത്തൂടെ പോകുന്നു എന്ന് വാട്സ്ആപ്പിൽ ചോദിക്കൂ. നിങ്ങൾക്ക് റൂട്ട് അറിയാമോ?',
 cap_en='Alappuzha routes are not fixed. Paths may change during monsoon or boat race days. Ask via WhatsApp which areas your trip will cover before you go. Do you know your route?',
 cap_mg='Alappuzha routes are not fixed. Paths may change during monsoon or boat race days. Ask via WhatsApp which areas your trip will cover before you go. Do you know your route?')

duo('rtt018', 'lake_vs_canal', 'B', 'park', '3 കാര്യം: റൂട്ട്', [('A', 'wide', 'അനന്തു, റൂട്ട് ചോദിക്കുമ്പോൾ 3 കാര്യം നോക്കൂ.'), ('V', 'V', 'ഗായത്രീ, വലിയ കായലാണോ ചെറിയ തോടാണോ?'), ('A', 'A', 'റേസ് ദിവസം മാറുമോ?'), ('V', 'wide', 'എഴുതി വാങ്ങൂ.')],
 'ചോദിക്കൂ\nഎഴുതി വാങ്ങൂ', topics.CTAS['route'][0], theme='tip',
 cap_ml='റൂട്ട് ചോദിക്കുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കൂ. വലിയ കായലാണോ ചെറിയ തോടാണോ? റേസ് ദിവസം മാറുമോ? എഴുതി വാങ്ങൂ. നിങ്ങൾക്ക് റൂട്ട് ചോദിക്കാൻ പറ്റുമോ?',
 cap_en='When asking about the route, note 3 things. Is it a large lake or a small canal? Will it change on race days? Get it in writing. Can you ask about the route?',
 cap_mg='When asking about the route, note 3 things. Is it a large lake or a small canal? Will it change on race days? Get it in writing. Can you ask about the route?')


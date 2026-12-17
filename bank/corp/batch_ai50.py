# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd213', 'startup_team', 'B', 'hotellobby', 'ഓഫീസ് ട്രിപ്പിന് ഇൻവോയ്സ് വേണോ?', [('A', 'wide', 'ജെയ്സൺ, ഓഫീസ് ട്രിപ്പിന് ഇൻവോയ്സ് വേണോ?'), ('V', 'V', 'നീതൂ, തീർച്ചയായും, ബുക്കിംഗ് സമയത്ത് തന്നെ പറയണം.'), ('A', 'A', 'പിന്നീട് ചോദിച്ചാൽ കിട്ടില്ലേ?'), ('V', 'wide', 'ചിലപ്പോൾ ബുദ്ധിമുട്ടാകാം, അതിനാൽ ആദ്യം തന്നെ വ്യക്തമാക്കുക.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് സുരക്ഷിതമാണ്.'), ('A', 'wide', 'ശരി, ഇനിമുതൽ ഇത് ഓർക്കാം.')],
 'ഇൻവോയ്സ് ആവശ്യമുണ്ടെങ്കിൽ\nമുൻകൂട്ടി പറയുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ഓഫീസ് ട്രിപ്പുകൾക്കായി ഇൻവോയ്സ് ആവശ്യമുണ്ടെങ്കിൽ ബുക്കിംഗ് സമയത്ത് തന്നെ പറയണം. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങാൻ മറക്കരുത്. നിങ്ങളുടെ ഓഫീസിലെ സുഹൃത്തുക്കൾക്ക് ഇത് അയക്കൂ.',
 cap_en='Need an invoice for office trips? Always mention it in advance during booking. Keep all confirmations in writing.',
 cap_mg='Office trip-nu invoice venam? Booking samayathu thanne parayanam. WhatsApp-il ezuthi vanguka.')

duo('cpd215', 'offsite_day', 'B', 'houseboat', 'ഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ എന്ത്?', [('A', 'wide', 'ബൈജൂ, ഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ പ്രധാനമായും എന്താണ് നോക്കേണ്ടത്?'), ('V', 'V', 'ലക്ഷ്മീ, ആളുകളുടെ എണ്ണം അവസാന നിമിഷം മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അത് വലിയ പ്രശ്നമാകുമോ?'), ('V', 'wide', 'ആഹാര ആവശ്യങ്ങളും മറ്റ് ക്രമീകരണങ്ങളും നേരത്തെ അറിയിക്കണം.'), ('V', 'V', 'സിംഗിൾ കോൺടാക്റ്റ് വഴി മാത്രം കാര്യങ്ങൾ സംസാരിക്കുക.'), ('A', 'wide', 'അത് ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ നല്ലതാണ്.')],
 'സിംഗിൾ കോൺടാക്റ്റ് വഴി\nകാര്യങ്ങൾ സംസാരിക്കുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ ആളുകളുടെ എണ്ണവും മറ്റ് കാര്യങ്ങളും ഒരാൾ മാത്രം സംസാരിക്കുക. ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. വാട്സാപ്പിൽ വിവരങ്ങൾ സൂക്ഷിക്കുക.',
 cap_en='Planning an offsite day? Keep a single contact person for all communications to avoid confusion.',
 cap_mg='Offsite day plan cheyyumpol aalukalude ennam oraal mathi sansarikkan. WhatsApp-il details vanguka.')

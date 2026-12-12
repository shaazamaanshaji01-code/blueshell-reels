# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd062', 'client_hosting', 'A', 'hotellobby', 'ക്ലയന്റ് യാത്രയിൽ ആഹാരം എങ്ങനെ?', [('A', 'wide', 'ജെയ്സൺ, ക്ലയന്റ് യാത്രകളിൽ ആഹാരക്രമം പ്രധാനമാണ്.'), ('V', 'V', 'നീതൂ, എന്ത് മെനുവാണ് ലഭിക്കുന്നത്?'), ('A', 'A', 'ആഹാരത്തിന്റെ ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയുക.'), ('V', 'wide', 'മെനു വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'ആഹാരക്രമം കൃത്യമായി\nചോദിച്ചു മനസ്സിലാക്കുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റ് യാത്രകളിൽ ഫുഡ് നീഡ്സ് മുൻകൂട്ടി ചർച്ച ചെയ്യുക. മെനു വിവരങ്ങൾ വാട്സാപ്പിൽ ഉറപ്പാക്കുക. ക്ലയന്റ് യാത്രകൾ പ്ലാൻ ചെയ്യാറുണ്ടോ?',
 cap_en='Food needs vary for client trips. Always confirm the menu details in writing. Do you host client trips often?',
 cap_mg='Client yatrayil food needs romba mukhyam aanu. Menu details whatsapp-il confirm cheyyuka. Ningal client trips plan cheyyarundo?')

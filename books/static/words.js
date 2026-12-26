const table = `
noCategory|Choisissez la catégorie qui convient.|Please choose a category.|اختر الصنف المناسب.
isbn|ISBN|ISBN|الرقم الدولي
fr|Français|French|الفرنسية
en|Anglais|English|الإنجليزية
ar|Arabe|Arabic|العربية
booksadmin|Création administrateur|Admin created|إنشاء مشرف
drop|Suppression de catégorie|Delete category|حذف الصنف
resolveAudit|Résolution|Resolution|حل
home|Accueil|Home|الرئيسية
catalog|Catalogue|Catalogue|الكتالوج
how|Comment ça marche ?|How it works|كيف يعمل؟
sell|Vendre un livre|Sell a book|بيع كتاب
login|Connexion|Sign in|تسجيل الدخول
register|Créer un compte|Create account|إنشاء حساب
logout|Déconnexion|Log out|تسجيل الخروج
profile|Mon profil|My profile|ملفي الشخصي
mine|Mes annonces|My listings|إعلاناتي
favorites|Favoris|Favorites|المفضلة
threads|Messagerie|Inbox|الرسائل
notices|Notifications|Notifications|الإشعارات
board|Administration|Administration|الإدارة
slogan|Le marché du livre,|Your book market,|سوق الكتب،
end|à portée de main.|at your fingertips.|في متناول يدك.
intro|Achetez et vendez vos livres entre lecteurs, partout au Maroc.|Buy and sell books with fellow readers across Morocco.|اشتر وبع الكتب بين القراء في جميع أنحاء المغرب.
search|Rechercher|Search|بحث
hint|Titre, auteur, ISBN…|Title, author, ISBN…|العنوان، المؤلف، الرقم الدولي…
cities|Toutes les villes|All cities|جميع المدن
all|Tous les livres|All books|كل الكتب
latest|Nouveautés|New arrivals|أضيفت مؤخرا
popular|Les plus populaires|Most popular|الأكثر شعبية
recommended|Suggestions de lecture|Recommended reading|قراءات مقترحة
featured|À la une|Featured|مميز
more|Voir tout|View all|عرض الكل
demo|Démo|Demo|تجريبي
demoInfo|Exemple fictif. Les comptes de démo ne peuvent pas répondre. Utilisez deux comptes locaux pour tester un échange.|Fictional listing. Demo sellers cannot reply. Use two local accounts to test an exchange.|مثال توضيحي. حسابات العرض لا ترد. استخدم حسابين محليين لتجربة التبادل.
find|Trouvez votre livre|Find your book|ابحث عن كتابك
chat|Discutez avec le vendeur|Chat with the seller|تواصل مع البائع
exchange|Échangez en lieu public et confirmez chacun la remise.|Meet in public and both confirm the handover.|التقيا في مكان عام وأكدا التسليم معًا.
about|À propos|About|من نحن
terms|Conditions|Terms|الشروط
privacy|Confidentialité|Privacy|الخصوصية
contactPage|Contact|Contact|اتصل بنا
aboutText|SoukConnect for Books relie les lecteurs du Maroc pour donner une seconde vie aux livres. Projet universitaire M114.|SoukConnect for Books connects readers across Morocco to give books a second life. M114 university project.|تجمع المنصة قراء المغرب لإعطاء الكتب حياة ثانية. مشروع جامعي.
termsText|Publiez vos propres livres et photos. Décrivez les défauts. Le règlement et la remise se font entre lecteurs. Aucun paiement ni envoi sur le site.|List your own books and photos. Disclose flaws. Payment and handover are between readers. No online payments or shipping.|انشر كتبك وصورك واذكر العيوب. يتم الدفع والتسليم بين القراء. لا دفع أو شحن عبر الموقع.
privacyText|Nom, photo et ville sont publics. Téléphone et courriel restent privés. Les parties voient leurs messages. Un administrateur peut examiner un message signalé. Les archives locales conservent les données. Contactez le responsable pour leur effacement.|Name, photo and city are public. Phone and email are private. Messages are visible to participants. An administrator can inspect reported messages. Local archives retain data. Contact the operator for erasure.|الاسم والصورة والمدينة علنية. الهاتف والبريد خاصان. الرسائل للطرفين ويمكن للمشرف فحص الرسائل المبلغ عنها. تحتفظ النسخ المحلية بالبيانات. تواصل مع المسؤول للحذف.
contactText|Contactez le responsable du poste pour vos données ou signalez une annonce depuis sa fiche. Pour écrire au vendeur, utilisez la messagerie.|Contact the local operator about your data or report a listing on its page. Use the inbox to contact sellers.|تواصل مع المسؤول المحلي بشأن بياناتك أو أبلغ عن إعلان من صفحته. استعمل الرسائل للتواصل مع البائع.
email|Adresse e-mail|Email|البريد الإلكتروني
name|Nom complet|Full name|الاسم الكامل
phone|Téléphone privé (facultatif)|Private phone (optional)|هاتف خاص (اختياري)
password|Mot de passe|Password|كلمة المرور
current|Mot de passe actuel|Current password|كلمة المرور الحالية
city|Ville|City|المدينة
photo|Photo facultative|Optional photo|صورة اختيارية
clear|Retirer la photo|Remove photo|حذف الصورة
recover|Mot de passe oublié|Forgot password|نسيت كلمة المرور
resend|Renvoyer le lien de vérification|Resend verification|إعادة إرسال رابط التحقق
verify|Confirmer mon e-mail|Verify email|تأكيد البريد
reset|Réinitialiser le mot de passe|Reset password|تعيين كلمة مرور جديدة
mail|Si votre adresse est éligible, ouvrez le lien reçu. En local, consultez le dossier privé books-data/mail.|If eligible, open the link sent to you. Locally check the private books-data/mail folder.|إذا كنت مؤهلاً افتح الرابط المرسل. محليا راجع مجلد books-data/mail الخاص.
deactivate|Désactiver mon compte|Deactivate account|تعطيل الحساب
change|Changer le mot de passe|Change password|تغيير كلمة المرور
save|Enregistrer|Save|حفظ
done|Opération réussie|Success|تم بنجاح
invalid|Vérifiez les champs du formulaire.|Check form fields.|راجع بيانات النموذج.
passwordHint|8 à 128 caractères. Évitez les mots de passe courants, les suites de chiffres seules et les variantes de votre nom ou adresse e-mail.|Use 8–128 characters. Avoid common passwords, digits alone, and variations of your name or email.|استخدم من 8 إلى 128 حرفًا. تجنب الكلمات الشائعة والأرقام وحدها وما يشبه اسمك أو بريدك.
passwordLength|Le mot de passe doit contenir entre 8 et 128 caractères.|Use 8 to 128 characters for your password.|يجب أن تتكون كلمة المرور من 8 إلى 128 حرفًا.
passwordBlank|Le mot de passe ne peut pas être composé uniquement d’espaces.|Your password cannot consist of spaces alone.|لا يمكن أن تكون كلمة المرور مسافات فقط.
passwordNumeric|Ce mot de passe ne contient que des chiffres. Ajoutez des lettres ou des mots.|This password contains only numbers. Add letters or words.|كلمة المرور أرقام فقط. أضف حروفًا أو كلمات.
passwordCommon|Ce mot de passe est trop courant. Essayez plusieurs mots sans lien entre eux.|This password is too common. Try several unrelated words.|كلمة المرور شائعة جدًا. جرّب عدة كلمات غير مرتبطة.
passwordSimilar|Ce mot de passe ressemble trop à votre nom ou à votre e-mail. Choisissez des mots différents.|This password is too similar to your name or email. Choose unrelated words.|كلمة المرور قريبة جدًا من اسمك أو بريدك. اختر كلمات مختلفة.
phoneInvalid|Numéro incorrect. Utilisez des chiffres, espaces, +, tirets ou parenthèses, ou laissez ce champ vide.|Use digits, spaces, +, hyphens or parentheses, or leave the phone blank.|استخدم أرقامًا ومسافات وعلامة + وشرطات وأقواس أو اترك الهاتف فارغًا.
emailInvalid|Vérifiez le format de votre adresse e-mail.|Check your email address format.|تحقق من صيغة البريد الإلكتروني.
showPassword|Afficher|Show|إظهار
hidePassword|Masquer|Hide|إخفاء
generatePassword|Générer un mot de passe|Generate password|توليد كلمة مرور
savePassword|Enregistrez le mot de passe généré dans votre gestionnaire avant de continuer.|Save the generated password in your password manager before continuing.|احفظ كلمة المرور المولدة في مدير كلمات المرور قبل المتابعة.
requiredField|Champ obligatoire|Required field|حقل مطلوب
weak|Choisissez un mot de passe unique de 8 caractères ou plus.|Choose a unique password of at least 8 characters.|اختر كلمة مرور فريدة من 8 أحرف على الأقل.
expired|Lien expiré ou déjà utilisé.|Link expired or used.|الرابط منتهي أو مستعمل.
duplicate|Cette adresse existe déjà.|Email already exists.|هذا البريد مسجل.
badLogin|Identifiants incorrects ou compte inactif.|Invalid credentials or inactive account.|بيانات غير صحيحة أو حساب غير نشط.
unverified|Confirmez votre e-mail avant de vous connecter.|Verify your email first.|أكد بريدك أولا.
limited|Trop de tentatives. Réessayez dans dix minutes.|Too many attempts. Retry in ten minutes.|محاولات كثيرة. أعد المحاولة بعد عشر دقائق.
imageError|JPEG, PNG ou WebP. 5 Mo et 12 mégapixels par photo, 6 photos maximum.|JPEG, PNG or WebP. 5 MB and 12 MP per photo, up to six.|صور JPEG أو PNG أو WebP بحد أقصى 6 صور و5 ميغابايت و12 ميغابكسل لكل صورة.
denied|Accès refusé. Vérifiez votre connexion.|Access denied. Check sign-in.|الدخول مرفوض. تحقق من تسجيل الدخول.
service|Service indisponible. Réessayez.|Service unavailable. Retry.|الخدمة غير متوفرة. حاول مجددا.
missing|Page introuvable|Page not found|الصفحة غير موجودة
conflict|Action en conflit avec les données actuelles.|Action conflicts with current data.|الإجراء يتعارض مع البيانات الحالية.
unavailable|Livre indisponible|Book unavailable|الكتاب غير متوفر
empty|Aucun résultat pour le moment.|Nothing here yet.|لا توجد نتائج حاليا.
filters|Filtres|Filters|تصفية
min|Prix min.|Min price|أدنى سعر
max|Prix max.|Max price|أعلى سعر
condition|État|Condition|الحالة
c0|Neuf|New|جديد
c1|Très bon état|Very good|جيد جدا
c2|Bon état|Good|جيد
c3|État acceptable|Acceptable|مقبول
sort|Trier par|Sort by|ترتيب
asc|Prix croissant|Price low to high|السعر تصاعدي
desc|Prix décroissant|Price high to low|السعر تنازلي
old|Plus anciens|Oldest|الأقدم
recent|Recherches récentes|Recent searches|عمليات البحث الأخيرة
next|Suivant|Next|التالي
prev|Précédent|Previous|السابق
editWarn|Toute modification refuse les demandes en attente.|Any change declines pending requests.|أي تعديل يرفض الطلبات المعلقة.
edit|Modifier|Edit|تعديل
delete|Supprimer|Delete|حذف
pause|Dépublier|Unpublish|إلغاء النشر
publish|Publier|Publish|نشر
title|Titre|Title|العنوان
author|Auteur|Author|المؤلف
description|Description|Description|الوصف
category|Catégorie|Category|الصنف
images|Photos|Photos|الصور
price|Prix (DH)|Price (MAD)|الثمن (درهم)
assist|Proposer un texte et une catégorie|Suggest copy and category|اقتراح نص وصنف
draft|Ouvrage proposé à la vente|Book for sale|كتاب للبيع
available|Disponible|Available|متوفر
sold|Vendu|Sold|مباع
reserved|Réservé|Reserved|محجوز
paused|Hors ligne|Unpublished|غير منشور
similar|Livres similaires|Similar titles|كتب مشابهة
reviews|Avis|Reviews|التقييمات
contact|Contacter le vendeur|Contact seller|مراسلة البائع
request|Demander à acheter|Request purchase|طلب الشراء
report|Signaler|Report|إبلاغ
reason|Motif|Reason|السبب
sure|Confirmer cette action ?|Confirm action?|تأكيد العملية؟
send|Envoyer|Send|إرسال
body|Votre message|Your message|رسالتك
message|Nouveau message|New message|رسالة جديدة
read|Marquer comme lu|Mark read|تعليم كمقروء
readAll|Tout marquer comme lu|Mark all read|تعليم الكل كمقروء
seen|Lu|Read|مقروء
pending|En attente|Pending|قيد الانتظار
accepted|Acceptée|Accepted|مقبول
refused|Refusée|Refused|مرفوض
cancelled|Annulée|Cancelled|ملغى
completed|Terminée|Completed|مكتمل
accept|Accepter|Accept|قبول
refuse|Refuser|Refuse|رفض
cancel|Annuler|Cancel|إلغاء
confirm|Je confirme la remise|Confirm handover|أؤكد التسليم
buyer_ok|Remise confirmée par l’acheteur|Buyer confirmed|أكد المشتري
seller_ok|Remise confirmée par le vendeur|Seller confirmed|أكد البائع
review|Avis vendeur|Seller review|تقييم البائع
stars|Note sur 5|Rating out of 5|التقييم من خمسة
history|Historique|History|السجل
place|Lieu public|Public place|مكان عام
date|Date et heure locales|Local date and time|التاريخ والوقت المحليان
propose|Proposer un rendez-vous|Suggest meeting|اقتراح لقاء
meeting|Rendez-vous|Meeting|لقاء
meeting_accepted|Rendez-vous accepté|Meeting accepted|تم قبول اللقاء
meeting_refused|Rendez-vous refusé|Meeting declined|تم رفض اللقاء
replaced|Remplacée|Replaced|تم تغييره
availability|Disponibilité modifiée|Availability changed|تغير التوفر
mute|Désactiver les notifications suivantes|Mute these notifications|كتم الإشعارات التالية
account|Compte|Account|الحساب
users|Utilisateurs|Users|المستخدمون
active|Actifs|Active|نشط
suspended|Suspendus|Suspended|موقوف
listings|Annonces|Listings|الإعلانات
requests|Demandes|Requests|الطلبات
reports|Signalements|Reports|البلاغات
settings|Paramètres|Settings|الإعدادات
publishing|Autoriser les publications|Allow publishing|السماح بالنشر
announcement|Annonce générale|Announcement|إعلان عام
keywords|Mots à surveiller, séparés par virgule|Watch words, comma separated|كلمات المراقبة بفواصل
repeat|Plusieurs signalements distincts|Multiple independent reports|بلاغات متعددة
keyword|Mot détecté|Keyword detected|كلمة مرصودة
rank|Ordre|Position|الترتيب
suspend|Suspendre|Suspend|إيقاف
activate|Réactiver|Reactivate|تنشيط
hide|Masquer|Hide|إخفاء
restore|Rétablir|Restore|استعادة
remove|Retirer|Remove|إزالة
hideReview|Masquer l’avis|Hide review|إخفاء التقييم
restoreReview|Rétablir l’avis|Restore review|استعادة التقييم
decision|Décision motivée|Reasoned decision|قرار معلل
resolve|Clôturer|Resolve|إغلاق
audit|Journal d’activité|Activity log|سجل النشاط
backup|Créer une sauvegarde|Create backup|نسخ احتياطي
download|Télécharger|Download|تنزيل
offline|Restauration hors ligne uniquement. Arrêtez le serveur et utilisez la commande restorebooks avec votre compte administrateur.|Offline restore only. Stop the server and use restorebooks with your admin account.|الاستعادة دون اتصال. أوقف الخادم واستعمل أمر restorebooks بحساب الإدارة.
language|Langue|Language|اللغة
close|Fermer|Close|إغلاق
`;
export const labels = Object.fromEntries(
  table
    .trim()
    .split("\n")
    .map((x) => {
      let [key, ...v] = x.split("|");
      return [key, v];
    }),
);

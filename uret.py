# -*- coding: utf-8 -*-
"""Almanca, İspanyolca, Fransızca, Portekizce (Brezilya) ve İtalyanca destek ve gizlilik sayfalarını üretir.

Kullanım: python3 -I uret.py   (depo kökünde; de/, es/, fr/, pt/, it/ klasörlerini yazar)
Türkçe ve İngilizce sayfalar (index.html, support.html, gizlilik.html, privacy.html) elle tutulur.
Metin değişirse yedi dilde birlikte güncellenmelidir.
"""
import html, os

EPOSTA = 'mehmetgencresmi@gmail.com'
ADRES = 'Doğu Mahallesi Kum Sokak No:5 Da:1, Pendik, İstanbul, Türkiye'

# Dil geçişi: her sayfada aynı sırayla. (kod, görünen ad, destek sayfası, gizlilik sayfası) kök klasöre göre.
DILLER = [
    ('tr', 'Türkçe', 'index.html', 'gizlilik.html'),
    ('en', 'English', 'support.html', 'privacy.html'),
    ('de', 'Deutsch', 'de/index.html', 'de/datenschutz.html'),
    ('es', 'Español', 'es/index.html', 'es/privacidad.html'),
    ('fr', 'Français', 'fr/index.html', 'fr/confidentialite.html'),
    ('it', 'Italiano', 'it/index.html', 'it/privacy.html'),
    ('pt', 'Português', 'pt/index.html', 'pt/privacidade.html'),
]

M = {
 'de': dict(
  lang='de', destek='Support', gizlilik='Datenschutzerklärung',
  d_baslik='Tario Support', d_aciklama='Support- und Kontaktseite für Tario, eine App zum Scannen von Dokumenten und für PDF.',
  d_ozet='Tario ist eine Telefon-App zum Scannen von Dokumenten, für PDF-Werkzeuge und zum Umwandeln von UDF-, Word- und Excel-Dateien in PDF. Ihre Dokumente werden auf Ihrem Gerät verarbeitet.',
  d_iletisim='Kontakt', d_iletisim_m='Für Fragen, Fehlermeldungen und Anregungen:',
  d_sorun='Wenn Sie ein Problem melden', d_sorun_g='Mit diesen Angaben können wir das Problem schneller verstehen:',
  d_madde=['Marke, Modell und Android-Version Ihres Telefons', 'Die Version der App (Einstellungen › Hilfe &amp; Support › Über Tario)', 'Der Schritt, bei dem das Problem auftritt'],
  d_not='Ihre Dokumente erreichen uns nicht. Bitte hängen Sie keine Dokumente mit Ausweisdaten, Unterschriften oder persönlichen Angaben an Ihre E-Mail an.',
  d_giz='Datenschutz', d_giz_m='Welche Daten die App wie verarbeitet, steht in der {link}.',
  g_baslik='Tario Datenschutzerklärung', g_aciklama='Datenschutzerklärung von Tario, einer App zum Scannen von Dokumenten und für PDF.',
  h1='Datenschutzerklärung', tarih='Gültig ab: 28. Dezember 2026',
  ozet='Tario verarbeitet und speichert Ihre Dokumente auf Ihrem Gerät. Ihre Dokumente, Scans, Signaturen und Ausweisbilder werden nicht an uns gesendet; die App hat keinen eigenen Server. Die App hat keine Konten, keine Werbung und keine Analysefunktionen.',
  s_sorumlu='Verantwortlicher', iletisim='Kontakt',
  s_cihaz='Auf Ihrem Gerät gespeicherte Daten',
  cihaz_g='Die folgenden Daten werden im Speicherbereich der App auf Ihrem Gerät abgelegt und nicht an uns gesendet. Wir haben keinen Zugriff darauf.',
  cihaz=['Dokumente, die Sie scannen oder importieren (PDF, UDF, Word, Excel, PowerPoint, Bilder), und die daraus erstellten Dateien', 'Ausweis- und Kartenscans', 'Ihre Signaturen', 'In Dokumenten erkannter Text und der für die Suche verwendete Index', 'Dokumentnamen, Ordner, Notizen und Vorschaubilder', 'App-Einstellungen (Design, Sprache, App-Sperre)'],
  yedek='Die App schaltet die Android-Cloud-Sicherung (Sicherung in Ihrem Google-Konto) für ihre Daten aus. Wenn Sie das Telefon wechseln, kann das von Ihnen verwendete Werkzeug zur Übertragung von Gerät zu Gerät App-Daten auf Ihr neues Telefon übertragen; diese Übertragung findet zwischen Ihren beiden Geräten statt und erreicht uns nicht.',
  s_izin='Berechtigungen', izin_g='Berechtigungen werden angefragt, wenn Sie die jeweilige Funktion starten. Mikrofon- und Standortzugriff werden nicht angefragt.',
  izin_b=['Berechtigung', 'Wofür'],
  izin=[('Kamera', 'Dokumente und Ausweise scannen. Bilder werden auf dem Gerät verarbeitet.'), ('Fotos', 'Von Ihnen ausgewählte Bilder in eine PDF-Datei umwandeln.'), ('Dateien', 'Nur die von Ihnen ausgewählten Dateien importieren.'), ('Fingerabdruck oder Gesichtserkennung', 'Die App-Sperre öffnen. Die Prüfung führt das Betriebssystem durch; Ihre biometrischen Daten erreichen die App nicht.')],
  s_ag='Funktionen, die eine Internetverbindung nutzen',
  ag_g='Die App verbindet sich in zwei Fällen mit dem Internet. In keinem Fall werden Ihre Dokumente, Bilder oder der erkannte Text gesendet.',
  ag_b=['Funktion', 'Empfänger', 'Gesendete Informationen', 'Zweck'],
  ag=[('Update-Prüfung (beim Start der App)', 'Expo (EAS Update)', 'Eine auf dem Gerät zufällig erzeugte Installationskennung, IP-Adresse, Angaben zu Plattform und App-Version, Kennungen fehlgeschlagener Updates und der Text eines Fehlers, der den Start verhindert hat', 'Updates herunterladen, Installationen und Fehler zählen'),
      ('Texterkennung und Dokumentenscan (Android)', 'Google (ML Kit, Google Play-Dienste)', 'Geräteinformationen (Hersteller, Modell, Betriebssystemversion), Paketname und Version der App, eine Installations- oder Gerätekennung, Leistungsmesswerte, Fehlercodes', 'Diagnose und Nutzungsanalyse durch Google')],
  ag_s='Die Installationskennung wird nicht mit Ihrem Namen oder einem Konto verknüpft; die App hat keine Konten. Unter Android kann das Modell für die Texterkennung über die Google Play-Dienste auf das Gerät geladen werden.',
  s_paylas='Teilen, Drucken und Zwischenablage',
  paylas='Wenn Sie ein Dokument teilen oder drucken, wird die Datei über das Betriebssystem an die von Ihnen gewählte App oder den Drucker übergeben. Ab dann gelten die Datenschutzbestimmungen dieser App. Kopierter Text wird in die Zwischenablage des Geräts gelegt.',
  s_sakla='Aufbewahrung und Löschung',
  sakla=['Gelöschte Dokumente bleiben 30 Tage unter „Zuletzt gelöscht“ und werden danach endgültig gelöscht. Sie können sie auch vorher endgültig löschen.', 'Temporäre Dateien können Sie in den Einstellungen löschen.', 'Wenn Sie die App deinstallieren, werden die App-Daten vom Gerät entfernt.'],
  s_ucuncu='Dritte und Übermittlung ins Ausland',
  ucuncu='Wir verkaufen Ihre Daten nicht und geben sie nicht zu Werbezwecken weiter. Die in der Tabelle oben genannten Informationen werden von Expo und Google verarbeitet; deren Server können sich außerhalb der Türkei befinden.',
  s_cocuk='Kinder', cocuk='Tario ist nicht für Kinder konzipiert. Über das in dieser Erklärung Genannte hinaus werden von niemandem personenbezogene Daten erhoben.',
  s_hak='Ihre Rechte',
  hak='Um Ihre Rechte nach Artikel 11 des türkischen Gesetzes Nr. 6698 zum Schutz personenbezogener Daten auszuüben, schreiben Sie an {eposta}. Da sich Ihre Dokumente auf Ihrem Gerät befinden, können wir sie weder einsehen noch berichtigen oder löschen; Sie können sie in der App selbst löschen.',
  hak_yerel='Je nach Wohnort stehen Ihnen nach dem dort geltenden Datenschutzrecht weitere Rechte zu, zum Beispiel nach der Datenschutz-Grundverordnung (DSGVO) in der Europäischen Union: Auskunft, Berichtigung, Löschung und Beschwerde bei der zuständigen Datenschutzaufsichtsbehörde. Auch dafür erreichen Sie uns unter der oben genannten Adresse.',
  s_kapsam='Geltungsbereich und Änderungen',
  kapsam='Diese Erklärung gilt für die Android-Version von Tario. Wenn sie sich ändert, wird die neue Fassung unter dieser Adresse veröffentlicht und das Gültigkeitsdatum angepasst. Wenn der App Werbung oder eine neue Datenverarbeitung hinzugefügt wird, wird die Erklärung vor der Veröffentlichung dieser Änderung aktualisiert.',
  kaynak='Bei Abweichungen zwischen den Sprachfassungen ist die türkische Fassung maßgeblich.',
 ),
 'es': dict(
  lang='es', destek='Soporte', gizlilik='Política de privacidad',
  d_baslik='Soporte de Tario', d_aciklama='Página de soporte y contacto de Tario, una aplicación para escanear documentos y trabajar con PDF.',
  d_ozet='Tario es una aplicación para el teléfono que permite escanear documentos, usar herramientas PDF y convertir archivos UDF, Word y Excel a PDF. Sus documentos se procesan en su dispositivo.',
  d_iletisim='Contacto', d_iletisim_m='Para preguntas, avisos de problemas y sugerencias:',
  d_sorun='Al informar de un problema', d_sorun_g='Estos datos nos ayudan a entender el problema más rápido:',
  d_madde=['La marca, el modelo y la versión de Android de su teléfono', 'La versión de la aplicación (Ajustes › Ayuda y soporte › Acerca de Tario)', 'El paso en el que aparece el problema'],
  d_not='Sus documentos no llegan a nosotros. No adjunte a su correo documentos que contengan datos de identidad, firmas o información personal.',
  d_giz='Privacidad', d_giz_m='La {link} explica qué datos trata la aplicación y cómo lo hace.',
  g_baslik='Política de privacidad de Tario', g_aciklama='Política de privacidad de Tario, una aplicación para escanear documentos y trabajar con PDF.',
  h1='Política de privacidad', tarih='Fecha de entrada en vigor: 28 de diciembre de 2026',
  ozet='Tario procesa y almacena sus documentos en su dispositivo. Sus documentos, escaneos, firmas e imágenes de documentos de identidad no se nos envían; la aplicación no tiene servidor propio. La aplicación no tiene cuentas, anuncios ni analítica.',
  s_sorumlu='Responsable del tratamiento', iletisim='Contacto',
  s_cihaz='Datos almacenados en su dispositivo',
  cihaz_g='Los siguientes datos se guardan en el almacenamiento de la aplicación en su dispositivo y no se nos envían. No tenemos acceso a ellos.',
  cihaz=['Los documentos que escanea o importa (PDF, UDF, Word, Excel, PowerPoint, imágenes) y los archivos que crea a partir de ellos', 'Los escaneos de documentos de identidad y tarjetas', 'Sus firmas', 'El texto reconocido en los documentos y el índice que se usa para la búsqueda', 'Los nombres de los documentos, las carpetas, las notas y las imágenes de vista previa', 'Los ajustes de la aplicación (tema, idioma, bloqueo de la aplicación)'],
  yedek='La aplicación desactiva la copia de seguridad en la nube de Android (copia en su cuenta de Google) para sus datos. Al cambiar de teléfono, la herramienta de transferencia de dispositivo a dispositivo que utilice puede pasar los datos de la aplicación al teléfono nuevo; esa transferencia se realiza entre sus dos dispositivos y no llega a nosotros.',
  s_izin='Permisos', izin_g='Los permisos se solicitan cuando usted inicia la acción correspondiente. La aplicación no solicita acceso al micrófono ni a la ubicación.',
  izin_b=['Permiso', 'Para qué se usa'],
  izin=[('Cámara', 'Escanear documentos y documentos de identidad. Las imágenes se procesan en el dispositivo.'), ('Fotos', 'Convertir en un archivo PDF las imágenes que usted elija.'), ('Archivos', 'Importar únicamente los archivos que usted elija.'), ('Huella digital o reconocimiento facial', 'Desbloquear el bloqueo de la aplicación. La comprobación la realiza el sistema operativo; sus datos biométricos no llegan a la aplicación.')],
  s_ag='Funciones que usan conexión a internet',
  ag_g='La aplicación se conecta a internet en dos casos. En ninguno de ellos se envían sus documentos, sus imágenes ni el texto reconocido.',
  ag_b=['Función', 'Destinatario', 'Información enviada', 'Finalidad'],
  ag=[('Comprobación de actualizaciones (al abrir la aplicación)', 'Expo (EAS Update)', 'Un identificador de instalación generado al azar en el dispositivo, la dirección IP, datos de la plataforma y de la versión de la aplicación, identificadores de actualizaciones fallidas y el texto de un error que impidió el inicio', 'Descargar actualizaciones, medir instalaciones y fallos'),
      ('Reconocimiento de texto y escaneo de documentos (Android)', 'Google (ML Kit, Servicios de Google Play)', 'Información del dispositivo (fabricante, modelo, versión del sistema operativo), nombre del paquete y versión de la aplicación, un identificador de instalación o de dispositivo, métricas de rendimiento, códigos de error', 'Diagnóstico y análisis de uso por parte de Google')],
  ag_s='El identificador de instalación no se vincula a su nombre ni a una cuenta; la aplicación no tiene cuentas. En Android, el modelo de reconocimiento de texto puede descargarse en el dispositivo a través de los Servicios de Google Play.',
  s_paylas='Compartir, imprimir y portapapeles',
  paylas='Cuando comparte o imprime un documento, el archivo se entrega a través del sistema operativo a la aplicación o a la impresora que usted elija. A partir de ese momento se aplican las condiciones de privacidad de esa aplicación. El texto que copia se coloca en el portapapeles del dispositivo.',
  s_sakla='Conservación y eliminación',
  sakla=['Los documentos que elimina permanecen 30 días en “Eliminados recientemente” y después se eliminan definitivamente. También puede eliminarlos definitivamente antes.', 'Puede borrar los archivos temporales en Ajustes.', 'Al desinstalar la aplicación se eliminan sus datos del dispositivo.'],
  s_ucuncu='Terceros y transferencias al extranjero',
  ucuncu='No vendemos sus datos ni los compartimos con fines publicitarios. La información indicada en la tabla anterior es tratada por Expo y Google; sus servidores pueden estar fuera de Turquía.',
  s_cocuk='Menores', cocuk='Tario no está diseñada para menores. No se recogen datos personales de nadie más allá de lo indicado en esta política.',
  s_hak='Sus derechos',
  hak='Para ejercer sus derechos conforme al artículo 11 de la Ley turca n.º 6698 de Protección de Datos Personales, escriba a {eposta}. Como sus documentos están en su dispositivo, no podemos verlos, corregirlos ni eliminarlos; usted puede eliminarlos desde la aplicación.',
  hak_yerel='Según el lugar donde resida, la normativa local de protección de datos puede reconocerle derechos adicionales; por ejemplo, el Reglamento General de Protección de Datos (RGPD) en la Unión Europea: acceso, rectificación, supresión y reclamación ante la autoridad de control competente. También para ello puede escribirnos a la dirección anterior.',
  s_kapsam='Ámbito y cambios',
  kapsam='Esta política se aplica a la versión de Tario para Android. Si cambia, la nueva versión se publicará en esta dirección y se actualizará la fecha de entrada en vigor. Si se añaden anuncios o un nuevo tratamiento de datos a la aplicación, la política se actualizará antes de que ese cambio se publique.',
  kaynak='En caso de discrepancia entre las versiones lingüísticas, prevalece la versión en turco.',
 ),
 'fr': dict(
  lang='fr', destek='Assistance', gizlilik='Politique de confidentialité',
  d_baslik='Assistance Tario', d_aciklama='Page d’assistance et de contact de Tario, une application de numérisation de documents et d’outils PDF.',
  d_ozet='Tario est une application pour téléphone qui permet de numériser des documents, d’utiliser des outils PDF et de convertir des fichiers UDF, Word et Excel en PDF. Vos documents sont traités sur votre appareil.',
  d_iletisim='Contact', d_iletisim_m='Pour vos questions, signalements de problème et suggestions :',
  d_sorun='Pour signaler un problème', d_sorun_g='Ces informations nous aident à comprendre le problème plus vite :',
  d_madde=['La marque, le modèle et la version d’Android de votre téléphone', 'La version de l’application (Paramètres › Aide et assistance › À propos de Tario)', 'L’étape à laquelle le problème apparaît'],
  d_not='Vos documents ne nous parviennent pas. Veuillez ne pas joindre à votre e-mail de documents contenant des données d’identité, des signatures ou des informations personnelles.',
  d_giz='Confidentialité', d_giz_m='La {link} explique quelles données l’application traite et comment.',
  g_baslik='Politique de confidentialité de Tario', g_aciklama='Politique de confidentialité de Tario, une application de numérisation de documents et d’outils PDF.',
  h1='Politique de confidentialité', tarih='Date d’entrée en vigueur : 28 décembre 2026',
  ozet='Tario traite et stocke vos documents sur votre appareil. Vos documents, numérisations, signatures et images de pièces d’identité ne nous sont pas envoyés ; l’application n’a pas de serveur propre. L’application ne comporte ni compte, ni publicité, ni outil d’analyse.',
  s_sorumlu='Responsable du traitement', iletisim='Contact',
  s_cihaz='Données stockées sur votre appareil',
  cihaz_g='Les données suivantes sont conservées dans l’espace de stockage de l’application sur votre appareil et ne nous sont pas envoyées. Nous n’y avons pas accès.',
  cihaz=['Les documents que vous numérisez ou importez (PDF, UDF, Word, Excel, PowerPoint, images) et les fichiers que vous créez à partir de ceux-ci', 'Les numérisations de pièces d’identité et de cartes', 'Vos signatures', 'Le texte reconnu dans les documents et l’index utilisé pour la recherche', 'Les noms des documents, les dossiers, les notes et les images d’aperçu', 'Les réglages de l’application (thème, langue, verrouillage de l’application)'],
  yedek='L’application désactive la sauvegarde cloud d’Android (sauvegarde dans votre compte Google) pour ses données. Lorsque vous changez de téléphone, l’outil de transfert d’appareil à appareil que vous utilisez peut copier les données de l’application sur votre nouveau téléphone ; ce transfert a lieu entre vos deux appareils et ne nous parvient pas.',
  s_izin='Autorisations', izin_g='Les autorisations sont demandées lorsque vous lancez l’action concernée. L’application ne demande pas l’accès au micro ni à la localisation.',
  izin_b=['Autorisation', 'Utilisation'],
  izin=[('Appareil photo', 'Numériser des documents et des pièces d’identité. Les images sont traitées sur l’appareil.'), ('Photos', 'Convertir en fichier PDF les images que vous choisissez.'), ('Fichiers', 'Importer uniquement les fichiers que vous choisissez.'), ('Empreinte digitale ou reconnaissance faciale', 'Déverrouiller le verrouillage de l’application. La vérification est effectuée par le système d’exploitation ; vos données biométriques ne parviennent pas à l’application.')],
  s_ag='Fonctions qui utilisent une connexion à internet',
  ag_g='L’application se connecte à internet dans deux cas. Dans aucun des deux, vos documents, vos images ou le texte reconnu ne sont envoyés.',
  ag_b=['Fonction', 'Destinataire', 'Informations envoyées', 'Finalité'],
  ag=[('Recherche de mises à jour (au démarrage de l’application)', 'Expo (EAS Update)', 'Un identifiant d’installation généré aléatoirement sur l’appareil, l’adresse IP, des informations sur la plateforme et la version de l’application, les identifiants des mises à jour ayant échoué et le texte d’une erreur ayant empêché le démarrage', 'Télécharger les mises à jour, mesurer les installations et les échecs'),
      ('Reconnaissance de texte et numérisation de documents (Android)', 'Google (ML Kit, services Google Play)', 'Des informations sur l’appareil (fabricant, modèle, version du système d’exploitation), le nom du paquet et la version de l’application, un identifiant d’installation ou d’appareil, des mesures de performance, des codes d’erreur', 'Diagnostic et analyse d’utilisation par Google')],
  ag_s='L’identifiant d’installation n’est associé ni à votre nom ni à un compte ; l’application ne comporte pas de compte. Sous Android, le modèle de reconnaissance de texte peut être téléchargé sur l’appareil par l’intermédiaire des services Google Play.',
  s_paylas='Partage, impression et presse-papiers',
  paylas='Lorsque vous partagez ou imprimez un document, le fichier est transmis par le système d’exploitation à l’application ou à l’imprimante que vous choisissez. Les conditions de confidentialité de cette application s’appliquent alors. Le texte que vous copiez est placé dans le presse-papiers de l’appareil.',
  s_sakla='Conservation et suppression',
  sakla=['Les documents que vous supprimez restent 30 jours dans « Supprimés récemment », puis sont définitivement supprimés. Vous pouvez aussi les supprimer définitivement avant ce délai.', 'Vous pouvez effacer les fichiers temporaires dans les Paramètres.', 'La désinstallation de l’application supprime ses données de l’appareil.'],
  s_ucuncu='Tiers et transferts à l’étranger',
  ucuncu='Nous ne vendons pas vos données et ne les partageons pas à des fins publicitaires. Les informations indiquées dans le tableau ci-dessus sont traitées par Expo et Google ; leurs serveurs peuvent se trouver hors de Turquie.',
  s_cocuk='Enfants', cocuk='Tario n’est pas conçue pour les enfants. Aucune donnée personnelle n’est collectée auprès de quiconque au-delà de ce qui est indiqué dans cette politique.',
  s_hak='Vos droits',
  hak='Pour exercer vos droits au titre de l’article 11 de la loi turque n° 6698 sur la protection des données personnelles, écrivez à {eposta}. Vos documents se trouvant sur votre appareil, nous ne pouvons ni les consulter, ni les corriger, ni les supprimer ; vous pouvez les supprimer dans l’application.',
  hak_yerel='Selon votre lieu de résidence, le droit local de la protection des données peut vous accorder des droits supplémentaires, par exemple le Règlement général sur la protection des données (RGPD) dans l’Union européenne : accès, rectification, effacement et réclamation auprès de l’autorité de contrôle compétente. Vous pouvez également nous écrire à l’adresse ci-dessus pour les exercer.',
  s_kapsam='Champ d’application et modifications',
  kapsam='Cette politique s’applique à la version Android de Tario. Si elle change, la nouvelle version est publiée à cette adresse et la date d’entrée en vigueur est mise à jour. Si de la publicité ou un nouveau traitement de données est ajouté à l’application, la politique est mise à jour avant la publication de ce changement.',
  kaynak='En cas de divergence entre les versions linguistiques, la version turque prévaut.',
 ),
 'pt': dict(
  lang='pt-BR', destek='Suporte', gizlilik='Política de privacidade',
  d_baslik='Suporte do Tario', d_aciklama='Página de suporte e contato do Tario, um app para digitalizar documentos e trabalhar com PDF.',
  d_ozet='O Tario é um app para celular que digitaliza documentos, oferece ferramentas de PDF e converte arquivos UDF, Word e Excel em PDF. Seus documentos são processados no seu dispositivo.',
  d_iletisim='Contato', d_iletisim_m='Para dúvidas, relatos de problemas e sugestões:',
  d_sorun='Ao relatar um problema', d_sorun_g='Estas informações nos ajudam a entender o problema mais rápido:',
  d_madde=['A marca, o modelo e a versão do Android do seu telefone', 'A versão do app (Ajustes › Ajuda e suporte › Sobre o Tario)', 'A etapa em que o problema aparece'],
  d_not='Seus documentos não chegam até nós. Não anexe ao e-mail documentos que contenham dados de identidade, assinaturas ou informações pessoais.',
  d_giz='Privacidade', d_giz_m='A {link} explica quais dados o app trata e como.',
  g_baslik='Política de privacidade do Tario', g_aciklama='Política de privacidade do Tario, um app para digitalizar documentos e trabalhar com PDF.',
  h1='Política de privacidade', tarih='Data de vigência: 28 de dezembro de 2026',
  ozet='O Tario processa e armazena seus documentos no seu dispositivo. Seus documentos, digitalizações, assinaturas e imagens de documentos de identidade não são enviados para nós; o app não tem servidor próprio. O app não tem contas, anúncios nem ferramentas de análise.',
  s_sorumlu='Controlador dos dados', iletisim='Contato',
  s_cihaz='Dados armazenados no seu dispositivo',
  cihaz_g='Os dados a seguir ficam no armazenamento do app no seu dispositivo e não são enviados para nós. Não temos acesso a eles.',
  cihaz=['Os documentos que você digitaliza ou importa (PDF, UDF, Word, Excel, PowerPoint, imagens) e os arquivos que você cria a partir deles', 'As digitalizações de documentos de identidade e cartões', 'Suas assinaturas', 'O texto reconhecido nos documentos e o índice usado na busca', 'Os nomes dos documentos, as pastas, as anotações e as imagens de prévia', 'As configurações do app (tema, idioma, bloqueio do app)'],
  yedek='O app desativa o backup em nuvem do Android (backup na sua Conta do Google) para os dados dele. Ao trocar de celular, a ferramenta de transferência de dispositivo para dispositivo que você usar pode levar os dados do app para o novo aparelho; essa transferência acontece entre os seus dois dispositivos e não chega até nós.',
  s_izin='Permissões', izin_g='As permissões são solicitadas quando você inicia a ação correspondente. O app não solicita acesso ao microfone nem à localização.',
  izin_b=['Permissão', 'Para que serve'],
  izin=[('Câmera', 'Digitalizar documentos e documentos de identidade. As imagens são processadas no dispositivo.'), ('Fotos', 'Converter em arquivo PDF as imagens que você escolher.'), ('Arquivos', 'Importar somente os arquivos que você escolher.'), ('Impressão digital ou reconhecimento facial', 'Desbloquear o bloqueio do app. A verificação é feita pelo sistema operacional; seus dados biométricos não chegam ao app.')],
  s_ag='Recursos que usam conexão com a internet',
  ag_g='O app se conecta à internet em dois casos. Em nenhum deles seus documentos, suas imagens ou o texto reconhecido são enviados.',
  ag_b=['Recurso', 'Destinatário', 'Informações enviadas', 'Finalidade'],
  ag=[('Verificação de atualizações (ao abrir o app)', 'Expo (EAS Update)', 'Um identificador de instalação gerado aleatoriamente no dispositivo, o endereço IP, dados da plataforma e da versão do app, identificadores de atualizações que falharam e o texto de um erro que impediu a abertura', 'Baixar atualizações, medir instalações e falhas'),
      ('Reconhecimento de texto e digitalização de documentos (Android)', 'Google (ML Kit, Google Play Services)', 'Informações do dispositivo (fabricante, modelo, versão do sistema operacional), nome do pacote e versão do app, um identificador de instalação ou de dispositivo, métricas de desempenho, códigos de erro', 'Diagnóstico e análise de uso pelo Google')],
  ag_s='O identificador de instalação não é vinculado ao seu nome nem a uma conta; o app não tem contas. No Android, o modelo de reconhecimento de texto pode ser baixado para o dispositivo por meio do Google Play Services.',
  s_paylas='Compartilhamento, impressão e área de transferência',
  paylas='Quando você compartilha ou imprime um documento, o arquivo é entregue pelo sistema operacional ao app ou à impressora que você escolher. A partir daí valem os termos de privacidade desse app. O texto que você copia é colocado na área de transferência do dispositivo.',
  s_sakla='Retenção e exclusão',
  sakla=['Os documentos que você exclui ficam 30 dias em “Excluídos recentemente” e depois são excluídos permanentemente. Você também pode excluí-los permanentemente antes disso.', 'Você pode limpar os arquivos temporários nos Ajustes.', 'Ao desinstalar o app, os dados dele são removidos do dispositivo.'],
  s_ucuncu='Terceiros e transferência internacional',
  ucuncu='Não vendemos seus dados nem os compartilhamos para fins de publicidade. As informações indicadas na tabela acima são tratadas pela Expo e pelo Google; os servidores dessas empresas podem estar fora da Turquia.',
  s_cocuk='Crianças', cocuk='O Tario não foi criado para crianças. Nenhum dado pessoal é coletado de ninguém além do que está indicado nesta política.',
  s_hak='Seus direitos',
  hak='Para exercer seus direitos previstos no artigo 11 da Lei turca nº 6698 de Proteção de Dados Pessoais, escreva para {eposta}. Como seus documentos estão no seu dispositivo, não podemos vê-los, corrigi-los nem excluí-los; você pode excluí-los no app.',
  hak_yerel='Dependendo de onde você mora, a legislação local de proteção de dados pode garantir direitos adicionais; por exemplo, a Lei Geral de Proteção de Dados (LGPD) no Brasil ou o Regulamento Geral sobre a Proteção de Dados (RGPD) na União Europeia: acesso, correção, eliminação e reclamação à autoridade de proteção de dados competente. Você também pode nos escrever no endereço acima para exercê-los.',
  s_kapsam='Abrangência e alterações',
  kapsam='Esta política se aplica à versão do Tario para Android. Se ela mudar, a nova versão será publicada neste endereço e a data de vigência será atualizada. Se anúncios ou um novo tratamento de dados forem adicionados ao app, a política será atualizada antes de essa alteração ser publicada.',
  kaynak='Em caso de divergência entre as versões em diferentes idiomas, prevalece a versão em turco.',
 ),
 'it': dict(
  lang='it', destek='Assistenza', gizlilik='Informativa sulla privacy',
  d_baslik='Assistenza Tario', d_aciklama='Pagina di assistenza e contatto di Tario, un’app per la scansione di documenti e per i PDF.',
  d_ozet='Tario è un’app per telefono che consente di scansionare documenti, usare strumenti PDF e convertire file UDF, Word ed Excel in PDF. I documenti vengono elaborati sul dispositivo.',
  d_iletisim='Contatti', d_iletisim_m='Per domande, segnalazioni di problemi e suggerimenti:',
  d_sorun='Per segnalare un problema', d_sorun_g='Queste informazioni ci aiutano a capire il problema più rapidamente:',
  d_madde=['Marca, modello e versione di Android del telefono', 'La versione dell’app (Impostazioni › Guida e assistenza › Informazioni su Tario)', 'Il passaggio in cui si presenta il problema'],
  d_not='I documenti non arrivano a noi. Si prega di non allegare all’e-mail documenti contenenti dati identificativi, firme o informazioni personali.',
  d_giz='Privacy', d_giz_m='L’{link} spiega quali dati tratta l’app e in che modo.',
  g_baslik='Informativa sulla privacy di Tario', g_aciklama='Informativa sulla privacy di Tario, un’app per la scansione di documenti e per i PDF.',
  h1='Informativa sulla privacy', tarih='Data di entrata in vigore: 28 dicembre 2026',
  ozet='Tario elabora e archivia i documenti sul dispositivo. Documenti, scansioni, firme e immagini dei documenti d’identità non vengono inviati a noi; l’app non ha un proprio server. L’app non prevede account, pubblicità né strumenti di analisi.',
  s_sorumlu='Titolare del trattamento', iletisim='Contatti',
  s_cihaz='Dati archiviati sul dispositivo',
  cihaz_g='I dati seguenti sono conservati nello spazio di archiviazione dell’app sul dispositivo e non vengono inviati a noi. Non vi abbiamo accesso.',
  cihaz=['I documenti scansionati o importati (PDF, UDF, Word, Excel, PowerPoint, immagini) e i file creati a partire da essi', 'Le scansioni di documenti d’identità e tessere', 'Le firme', 'Il testo riconosciuto nei documenti e l’indice usato per la ricerca', 'I nomi dei documenti, le cartelle, le note e le immagini di anteprima', 'Le impostazioni dell’app (tema, lingua, blocco app)'],
  yedek='L’app disattiva il backup cloud di Android (backup nell’Account Google) per i propri dati. Quando si cambia telefono, lo strumento di trasferimento da dispositivo a dispositivo utilizzato può copiare i dati dell’app sul nuovo telefono; il trasferimento avviene tra i due dispositivi e non arriva a noi.',
  s_izin='Autorizzazioni', izin_g='Le autorizzazioni vengono richieste quando si avvia l’azione corrispondente. L’app non richiede l’accesso al microfono né alla posizione.',
  izin_b=['Autorizzazione', 'A cosa serve'],
  izin=[('Fotocamera', 'Scansionare documenti e documenti d’identità. Le immagini vengono elaborate sul dispositivo.'), ('Foto', 'Convertire in un file PDF le immagini scelte dall’utente.'), ('File', 'Importare solo i file scelti dall’utente.'), ('Impronta digitale o riconoscimento del volto', 'Sbloccare il blocco app. La verifica è eseguita dal sistema operativo; i dati biometrici non arrivano all’app.')],
  s_ag='Funzioni che usano la connessione a internet',
  ag_g='L’app si connette a internet in due casi. In nessuno dei due vengono inviati i documenti, le immagini o il testo riconosciuto.',
  ag_b=['Funzione', 'Destinatario', 'Informazioni inviate', 'Finalità'],
  ag=[('Verifica degli aggiornamenti (all’avvio dell’app)', 'Expo (EAS Update)', 'Un identificativo di installazione generato casualmente sul dispositivo, l’indirizzo IP, informazioni sulla piattaforma e sulla versione dell’app, gli identificativi degli aggiornamenti non riusciti e il testo di un errore che ha impedito l’avvio', 'Scaricare gli aggiornamenti, misurare installazioni ed errori'),
      ('Riconoscimento del testo e scansione dei documenti (Android)', 'Google (ML Kit, Google Play Services)', 'Informazioni sul dispositivo (produttore, modello, versione del sistema operativo), nome del pacchetto e versione dell’app, un identificativo di installazione o del dispositivo, metriche sulle prestazioni, codici di errore', 'Diagnostica e analisi dell’utilizzo da parte di Google')],
  ag_s='L’identificativo di installazione non è associato al nome dell’utente né a un account; l’app non prevede account. Su Android, il modello di riconoscimento del testo può essere scaricato sul dispositivo tramite Google Play Services.',
  s_paylas='Condivisione, stampa e appunti',
  paylas='Quando si condivide o si stampa un documento, il file viene passato tramite il sistema operativo all’app o alla stampante scelta. Da quel momento valgono le condizioni sulla privacy di tale app. Il testo copiato viene inserito negli appunti del dispositivo.',
  s_sakla='Conservazione ed eliminazione',
  sakla=['I documenti eliminati restano per 30 giorni in “Eliminati di recente” e poi vengono eliminati definitivamente. È possibile eliminarli definitivamente anche prima.', 'I file temporanei possono essere cancellati dalle Impostazioni.', 'La disinstallazione dell’app rimuove i dati dell’app dal dispositivo.'],
  s_ucuncu='Terzi e trasferimenti all’estero',
  ucuncu='Non vendiamo i dati e non li condividiamo a fini pubblicitari. Le informazioni indicate nella tabella sopra sono trattate da Expo e Google; i loro server possono trovarsi fuori dalla Turchia.',
  s_cocuk='Minori', cocuk='Tario non è progettata per i minori. Non vengono raccolti dati personali di nessuno oltre a quanto indicato in questa informativa.',
  s_hak='Diritti dell’utente',
  hak='Per esercitare i diritti previsti dall’articolo 11 della legge turca n. 6698 sulla protezione dei dati personali, scrivere a {eposta}. Poiché i documenti si trovano sul dispositivo, non possiamo visualizzarli, correggerli né eliminarli; è possibile eliminarli dall’app.',
  hak_yerel='A seconda del luogo di residenza, la normativa locale sulla protezione dei dati può riconoscere ulteriori diritti, ad esempio il Regolamento generale sulla protezione dei dati (GDPR) nell’Unione europea: accesso, rettifica, cancellazione e reclamo all’autorità di controllo competente. Anche per esercitarli è possibile scriverci all’indirizzo indicato sopra.',
  s_kapsam='Ambito di applicazione e modifiche',
  kapsam='Questa informativa riguarda la versione Android di Tario. In caso di modifiche, la nuova versione viene pubblicata a questo indirizzo e la data di entrata in vigore viene aggiornata. Se all’app vengono aggiunti annunci pubblicitari o un nuovo trattamento di dati, l’informativa viene aggiornata prima della pubblicazione di tale modifica.',
  kaynak='In caso di divergenze tra le versioni linguistiche, prevale la versione in turco.',
 ),
}


def dil_listesi(etkin, tur, on):
    """Sayfanın altındaki dil geçişi. tur: 2 destek, 3 gizlilik; on: köke göre önek ('' ya da '../')."""
    p = []
    for d in DILLER:
        if d[0] == etkin:
            p.append(f'<strong>{d[1]}</strong>')
        else:
            lang = 'pt-BR' if d[0] == 'pt' else d[0]
            p.append(f'<a href="{on}{d[tur]}" lang="{lang}" hreflang="{lang}">{d[1]}</a>')
    return '<nav class="diller" aria-label="Languages">' + ' · '.join(p) + '</nav>'


def bas(m, baslik, aciklama):
    return f'''<!doctype html>
<html lang="{m['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{baslik}</title>
<meta name="description" content="{html.escape(aciklama, quote=True)}">
<link rel="stylesheet" href="../style.css">
</head>
<body>
<main>
'''


def destek(kod, m, gizlilik_dosyasi):
    link = f'<a href="{gizlilik_dosyasi}">{m["gizlilik"]}</a>'
    return bas(m, m['d_baslik'], m['d_aciklama']) + f'''<header class="ust">
  <a class="ad" href="./">Tario</a>
  <nav><a href="{gizlilik_dosyasi}">{m['gizlilik']}</a></nav>
</header>

<h1>{m['destek']}</h1>
<p class="ozet">{m['d_ozet']}</p>

<div class="kutu">
  <p><strong>{m['d_iletisim']}</strong></p>
  <p>{m['d_iletisim_m']} <a href="mailto:{EPOSTA}">{EPOSTA}</a></p>
</div>

<h2>{m['d_sorun']}</h2>
<p>{m['d_sorun_g']}</p>
<ul>
''' + ''.join(f'  <li>{x}</li>\n' for x in m['d_madde']) + f'''</ul>
<p>{m['d_not']}</p>

<h2>{m['d_giz']}</h2>
<p>{m['d_giz_m'].format(link=link)}</p>

<footer>Tario · Mehmet Genç{dil_listesi(kod, 2, '../')}</footer>
</main>
</body>
</html>
'''


def gizlilik(kod, m):
    eposta = f'<a href="mailto:{EPOSTA}">{EPOSTA}</a>'
    tablo = lambda b, satirlar: ('<div class="tablo">\n<table>\n  <thead><tr>' + ''.join(f'<th>{x}</th>' for x in b) + '</tr></thead>\n  <tbody>\n'
                                 + ''.join('    <tr>' + ''.join(f'<td>{x}</td>' for x in s) + '</tr>\n' for s in satirlar) + '  </tbody>\n</table>\n</div>\n')
    liste = lambda l: '<ul>\n' + ''.join(f'  <li>{x}</li>\n' for x in l) + '</ul>\n'
    return bas(m, m['g_baslik'], m['g_aciklama']) + f'''<header class="ust">
  <a class="ad" href="./">Tario</a>
  <nav><a href="./">{m['destek']}</a></nav>
</header>

<h1>{m['h1']}</h1>
<p class="tarih">{m['tarih']}</p>

<p class="ozet">{m['ozet']}</p>

<h2>{m['s_sorumlu']}</h2>
<p>Mehmet Genç<br>{ADRES}<br>{m['iletisim']}: {eposta}</p>

<h2>{m['s_cihaz']}</h2>
<p>{m['cihaz_g']}</p>
{liste(m['cihaz'])}<p>{m['yedek']}</p>

<h2>{m['s_izin']}</h2>
<p>{m['izin_g']}</p>
{tablo(m['izin_b'], m['izin'])}
<h2>{m['s_ag']}</h2>
<p>{m['ag_g']}</p>
{tablo(m['ag_b'], m['ag'])}<p>{m['ag_s']}</p>

<h2>{m['s_paylas']}</h2>
<p>{m['paylas']}</p>

<h2>{m['s_sakla']}</h2>
{liste(m['sakla'])}
<h2>{m['s_ucuncu']}</h2>
<p>{m['ucuncu']}</p>

<h2>{m['s_cocuk']}</h2>
<p>{m['cocuk']}</p>

<h2>{m['s_hak']}</h2>
<p>{m['hak'].format(eposta=eposta)}</p>
<p>{m['hak_yerel']}</p>

<h2>{m['s_kapsam']}</h2>
<p>{m['kapsam']}</p>
<p>{m['kaynak']}</p>

<footer>Tario · Mehmet Genç · <a href="./">{m['destek']}</a>{dil_listesi(kod, 3, '../')}</footer>
</main>
</body>
</html>
'''


if __name__ == '__main__':
    for d in DILLER:
        kod = d[0]
        if kod not in M:
            continue
        os.makedirs(kod, exist_ok=True)
        gd = d[3].split('/')[1]
        open(os.path.join(kod, 'index.html'), 'w', encoding='utf-8').write(destek(kod, M[kod], gd))
        open(os.path.join(kod, gd), 'w', encoding='utf-8').write(gizlilik(kod, M[kod]))
        print(kod, 'yazıldı:', f'{kod}/index.html', f'{kod}/{gd}')
    # Türkçe ve İngilizce sayfalara yapıştırılacak dil geçişi satırları:
    for kod, tur, ad in [('tr', 2, 'index.html'), ('en', 2, 'support.html'), ('tr', 3, 'gizlilik.html'), ('en', 3, 'privacy.html')]:
        print(ad, '→', dil_listesi(kod, tur, ''))

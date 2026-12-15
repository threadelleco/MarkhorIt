"""Deutsche Rechtstexte.

Same structure and placeholders as en_legal.py. A careful starting point,
not legal advice: have it reviewed by a lawyer before relying on it in
Germany, Austria or Switzerland.
"""

UPDATED = "15. Dezember 2026"

DRAFT_NOTE = ("Einige Unternehmensangaben auf dieser Seite werden noch bestätigt. "
              "Die Seite wird vor dem offiziellen Start der Website vervollständigt.")

FORM_ROUTE = {
    "endpoint": "Wenn Sie das Projektformular absenden, werden Ihre Angaben verschlüsselt an unseren Formulardienst {provider} übertragen, der sie an unser Postfach weiterleitet. Der Anbieter verarbeitet die Daten ausschließlich in unserem Auftrag.",
    "mailto": "Wenn Sie das Projektformular absenden, lädt diese Website nichts hoch. Ihr eigenes E-Mail-Programm öffnet sich mit Ihren ausgefüllten Angaben, und die Nachricht erreicht uns nur, wenn Sie auf Senden klicken. Sie wird dann von unserem E-Mail-Anbieter verarbeitet.",
}

PAGES = {
    "privacy": {
        "title": "Datenschutzerklärung | Markhor IT Solution",
        "desc": "Wie Markhor IT Solution personenbezogene Daten auf dieser Website und bei Ihrer Kontaktaufnahme verarbeitet.",
        "h1": "Datenschutzerklärung",
        "intro": "Diese Erklärung beschreibt, welche personenbezogenen Daten wir über diese Website erheben, warum wir das tun und welche Rechte Sie haben.",
        "sections": [
            ("Verantwortlicher", [
                "Verantwortlich für die über diese Website erhobenen personenbezogenen Daten ist {legal_name}, handelnd unter {brand}, {address}.",
                "Kontakt für Datenschutzfragen: {email}.",
            ]),
            ("Welche Daten wir erheben", [
                "Wir erheben nur, was Sie uns selbst senden und was technisch nötig ist, um die Website bereitzustellen.",
                ("ul", [
                    "Anfragedaten: Wenn Sie das Projektformular nutzen, erhalten wir Ihren Namen, Ihre E-Mail-Adresse und Ihre Antworten (zum Beispiel Leistung, Land, Art des Unternehmens, Budgetrahmen, Projektbeschreibung und bevorzugter Kontaktweg). Telefon- oder WhatsApp-Nummer und Unternehmen sind freiwillig.",
                    "E-Mails und Nachrichten, die Sie uns direkt senden.",
                    "Server-Logdaten: Unser Hosting-Anbieter erfasst technische Daten wie IP-Adresse, Datum und Uhrzeit, aufgerufene Seite und Browsertyp, um die Website auszuliefern und sicher zu betreiben.",
                ]),
                "Auf dieser Website setzen wir keine Analyse-Tools, Werbe-Pixel oder Tracking-Cookies ein.",
            ]),
            ("Zwecke und Rechtsgrundlagen", [
                ("ul", [
                    "Beantwortung Ihrer Anfrage und Erstellung eines Angebots: vorvertragliche Maßnahmen auf Ihre Anfrage oder unser berechtigtes Interesse an der Beantwortung geschäftlicher Anfragen (Art. 6 Abs. 1 lit. b und f DSGVO).",
                    "Bereitstellung und Sicherheit der Website: unser berechtigtes Interesse an einer funktionierenden, sicheren Website (Art. 6 Abs. 1 lit. f DSGVO).",
                    "Erfüllung gesetzlicher Pflichten, etwa Aufbewahrungspflichten (Art. 6 Abs. 1 lit. c DSGVO).",
                ]),
                "Wir verkaufen Ihre personenbezogenen Daten nie und nutzen sie nicht für automatisierte Entscheidungen über Sie.",
            ]),
            ("Hosting", [
                "Diese Website wird bei GitHub Pages gehostet, einem Dienst der GitHub, Inc., USA. GitHub verarbeitet Server-Logdaten einschließlich IP-Adressen, um die Website auszuliefern. GitHub nimmt am EU-U.S. Data Privacy Framework teil. Weitere Informationen: Datenschutzerklärung von GitHub.",
            ]),
            ("Wie Anfragen uns erreichen", [
                "{form_route}",
            ]),
            ("Schriftarten", [
                "Alle Schriftarten sind auf unserer eigenen Website gespeichert. Ihr Browser stellt keine Verbindung zu Google Fonts oder einem anderen Schriftdienst her.",
            ]),
            ("WhatsApp- und Buchungslinks", [
                "Wenn Sie uns über WhatsApp kontaktieren oder ein Gespräch über einen Terminlink buchen, verlassen Sie diese Website, und es gilt die Datenschutzerklärung des jeweiligen Anbieters.",
            ]),
            ("Speicherung in Ihrem Browser", [
                "Wenn Sie über die Sprachauswahl eine Sprache wählen, speichert Ihr Browser diese Wahl lokal (localStorage), damit die Website nicht erneut fragt. Die Angabe bleibt auf Ihrem Gerät, wird nicht an uns übermittelt und nicht für Tracking genutzt. Sie können sie jederzeit in Ihren Browsereinstellungen löschen.",
            ]),
            ("Speicherdauer", [
                "Anfragen, aus denen kein Projekt entsteht, löschen wir innerhalb von 24 Monaten. Kundendaten bewahren wir so lange auf, wie das Gesetz es verlangt. Server-Logdaten speichert der Hosting-Anbieter aus Sicherheitsgründen für kurze Zeit.",
            ]),
            ("Ihre Rechte", [
                "Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit, das Recht, der Verarbeitung zu widersprechen, sowie das Recht, eine Einwilligung jederzeit zu widerrufen. Schreiben Sie an {email}. Sie können sich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren.",
            ]),
            ("Änderungen", [
                "Wir aktualisieren diese Seite, wenn sich der Umgang mit Daten ändert, etwa wenn wir ein Analyse- oder Buchungstool einführen. Das Datum oben zeigt den aktuellen Stand.",
            ]),
        ],
    },
    "terms": {
        "title": "Nutzungsbedingungen | Markhor IT Solution",
        "desc": "Die Bedingungen für die Nutzung der Website von Markhor IT Solution, einschließlich Informationen, Haftung und anwendbarem Recht.",
        "h1": "Nutzungsbedingungen",
        "intro": "Diese Bedingungen gelten für die Nutzung dieser Website. Projekte werden durch ein gesondertes schriftliches Angebot oder einen Vertrag geregelt.",
        "sections": [
            ("Über diese Bedingungen", [
                "Diese Website wird von {legal_name}, handelnd unter {brand}, betrieben. Mit der Nutzung erklären Sie sich mit diesen Bedingungen einverstanden.",
            ]),
            ("Informationen auf dieser Website", [
                "Wir erstellen die Inhalte dieser Website sorgfältig, sie sind jedoch allgemeine Informationen und keine fachliche Beratung für Ihren Einzelfall. Leistungsbeschreibungen stellen kein Angebot dar. Umfang, Zeitplan und Preis eines Projekts werden in einem schriftlichen Angebot festgelegt, das Sie freigeben.",
                "Als Demonstrationsprojekte gekennzeichnete Projekte sind Konzepte, die unsere Arbeitsweise zeigen. Sie sind keine Kundenarbeiten und treffen keine Aussagen über Ergebnisse.",
            ]),
            ("Keine garantierten Ergebnisse", [
                "Wir versprechen keine bestimmten Rankings, Besucherzahlen, Leads oder Umsätze. Suchmaschinen, Werbeplattformen und Märkte liegen außerhalb unserer Kontrolle. Wir verpflichten uns zu der in Ihrem Angebot vereinbarten Arbeit und Berichterstattung.",
            ]),
            ("Geistiges Eigentum", [
                "Texte, Design, Grafiken und Code dieser Website gehören {brand} oder werden mit Erlaubnis verwendet. Produkt- und Plattformnamen sind Marken ihrer jeweiligen Inhaber.",
            ]),
            ("Links zu anderen Websites", [
                "Wir verlinken andere Websites zu Ihrer Information. Für deren Inhalte und Praktiken sind wir nicht verantwortlich.",
            ]),
            ("Haftung", [
                "Soweit gesetzlich zulässig, haften wir nicht für Schäden aus der Nutzung dieser Website. Nichts in diesen Bedingungen beschränkt eine Haftung, die gesetzlich nicht beschränkt werden kann.",
            ]),
            ("Anwendbares Recht", [
                "Für diese Bedingungen gilt das Recht von {country}, sofern Ihnen das Recht Ihres Wohnsitzlandes keine unverzichtbaren Rechte gewährt.",
            ]),
            ("Kontakt", ["Fragen zu diesen Bedingungen: {email}."]),
        ],
    },
    "cookies": {
        "title": "Cookie-Richtlinie | Markhor IT Solution",
        "desc": "Diese Website verwendet keine Tracking-Cookies. Hier steht, was in Ihrem Browser gespeichert wird und warum.",
        "h1": "Cookie-Richtlinie",
        "intro": "Kurz gesagt: Diese Website verwendet keine Cookies für Tracking, Analyse oder Werbung.",
        "sections": [
            ("Was wir verwenden", [
                ("ul", [
                    "Diese Website setzt keine Cookies.",
                    "Sprachwahl: Wenn Sie eine Sprache wählen, speichert Ihr Browser diese Wahl im localStorage unter dem Schlüssel mk-lang. Sie dient nur dazu, die Website in Ihrer Sprache anzuzeigen, und wird nie an uns übermittelt.",
                ]),
            ]),
            ("Dienste Dritter", [
                "Unser Hosting-Anbieter kann technisch notwendige Verfahren nutzen, um die Website sicher auszuliefern. Wenn wir künftig Analyse-, Chat- oder Buchungstools einsetzen, aktualisieren wir zuerst diese Seite und holen Ihre Einwilligung ein, wo das Gesetz es verlangt.",
            ]),
            ("Gespeicherte Daten entfernen", [
                "Sie können Websitedaten jederzeit in Ihren Browsereinstellungen löschen. Die Website funktioniert auch ohne sie normal.",
            ]),
        ],
    },
    "legal-notice": {
        "title": "Impressum | Markhor IT Solution",
        "desc": "Impressum und Anbieterkennzeichnung der Website von Markhor IT Solution.",
        "h1": "Impressum",
        "intro": "Angaben zum Anbieter dieser Website.",
        "sections": [
            ("Anbieter", [
                "{legal_name}",
                "{brand}",
                "{address}",
            ]),
            ("Kontakt", ["E-Mail: {email}", "{phone_line}"]),
            ("Verantwortlich für den Inhalt", ["{legal_name}, Anschrift wie oben."]),
            ("Haftung für Inhalte und Links", [
                "Wir halten die Inhalte dieser Website richtig und aktuell, können aber nicht garantieren, dass sie jederzeit vollständig sind. Für die Inhalte verlinkter externer Websites sind wir nicht verantwortlich; dafür sind allein deren Betreiber verantwortlich.",
            ]),
        ],
    },
}

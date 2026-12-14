[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Català](README.ca.md) | [Italiano](README.it.md) | [简体中文](README.zh-CN.md) | [Русский](README.ru.md) | [Bahasa Indonesia](README.id.md) | [Polski](README.pl.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | **Ελληνικά** | [Türkçe](README.tr.md) | [עברית](README.he.md)

# Σχετικά

Αυτόματη μεταφορά εκτελέσιμων του PlayStation 5 και PlayStation 4 σε εγγενή δυαδικά για Linux, Windows και macOS (συν έναν πειραματικό στόχο για iOS).

Το Ryty είναι ένα fork του AnyPS5 - δείτε τις ευχαριστίες στο κύριο README.

Περιλαμβάνει έναν [relinker](../../core/relinker) που μετατρέπει το εκτελέσιμο αρχείο στη εγγενή (native) μορφή του συστήματος-στόχου, καθώς και υλοποιήσεις των [βιβλιοθηκών συστήματος prx](../../core/libs/prx) κατάλληλες για δυναμική σύνδεση (dynamic linking). Χωρίς εξομοίωση (emulation) ή ξεχωριστή διεργασία κατά τον χρόνο εκτέλεσης.

[Χρήση](USAGE.md), [Οδηγίες μεταγλώττισης (Build)](../dev/BUILD.md), [Αρχιτεκτονική](../dev/ARCHITECTURE.md), [Τεχνικό χρέος του έργου](../dev/TechnicalDebt.md), [Κανόνες στυλ κώδικα](../dev/CONVENTIONS.md), [Πώς να συνεισφέρετε](../../CONTRIBUTING.md)

## Κατάσταση

[![Libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[Ιστορικό προόδου](https://aarvsn.github.io/Ryty/history.html)

<sub>* Βιβλιοθήκες συστήματος: ποσοστό των συναρτήσεων που είναι γνωστές στο έργο μέχρι στιγμής (δηλωμένες στο [core/libs/prx](../../core/libs/prx)), και όχι του συνόλου των συναρτήσεων συστήματος του PS5. Το σύνολο αυξάνεται καθώς δηλώνονται περισσότερες συναρτήσεις.</sub>

Οι μη υποστηριζόμενες ή απροσδόκητες καταστάσεις προκαλούν μια εξαίρεση (exception) της C++, συνήθως std::runtime_error. Μια εξαίρεση που δεν συλλαμβάνεται εκτυπώνει το what() της στο stderr και τερματίζει τη διεργασία.

Ο [αναμεταγλωττιστής shaders (shader recompiler)](../../core/shader/recompiler/Recompiler.cpp) παράγει επιτυχώς SPIR-V (επικυρωμένο μέσω [Spirv-Tools](../../3rdparty/SPIRV-Tools)) όταν χτίζεται με το ANYPS5_ENABLE_SPIRV_TOOLS.

## Συμβατότητα

Η κατάσταση κάθε παιχνιδιού και οι αναφορές δοκιμών βρίσκονται στις συζητήσεις του GitHub, ένα νήμα ανά τίτλο. Δείτε τη [λίστα συμβατότητας παιχνιδιών](COMPATIBILITY.md) για τα δοκιμασμένα παιχνίδια και τα γνωστά προβλήματα.

## Αντιστοίχιση εισόδου (Input mapping)

Υποστηρίζονται χειριστήρια παιχνιδιών με αντιστοίχιση SDL, συμπεριλαμβανομένων των αναλογικών μοχλών και των σκανδαλών. Ο έλεγχος με πληκτρολόγιο και ποντίκι μπορεί να ρυθμιστεί μέσω ενός αρχείου `ryty-input.ini`. Δείτε την [αντιστοίχιση εισόδου](INPUT_MAPPING.md) για τις υποστηριζόμενες συσκευές και τη μορφή ρύθμισης.

## Αποποίηση ευθυνών

Αυτό το έργο προορίζεται για σκοπούς διαλειτουργικότητας, έρευνας, διατήρησης και συμβατότητας. Δεν περιλαμβάνει, δεν διανέμει και δεν απαιτεί λογισμικό που προστατεύεται από πνευματικά δικαιώματα, υλικολογισμικό (firmware), κρυπτογραφικά κλειδιά ή ιδιόκτητες βιβλιοθήκες. Οι χρήστες είναι υπεύθυνοι να διασφαλίζουν ότι οποιοδήποτε εκτελέσιμο αρχείο χρησιμοποιείται με αυτό το έργο έχει αποκτηθεί και χρησιμοποιείται σύμφωνα με τους ισχύοντες νόμους και τους αντίστοιχους όρους άδειας χρήσης.

Το Ryty είναι ένα ανεξάρτητο έργο και δεν συνδέεται, δεν εξουσιοδοτείται και δεν υποστηρίζεται από τη Sony Interactive Entertainment. Τα «PlayStation» και «PS5» είναι εμπορικά σήματα της Sony Interactive Entertainment Inc.

## Άδεια χρήσης

Αυτό το έργο διανέμεται υπό την άδεια GNU General Public License έκδοση 2 μόνο.

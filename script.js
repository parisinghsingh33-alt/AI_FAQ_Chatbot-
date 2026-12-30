async function translateText() {

    const input = document.getElementById("inputText").value;
    const source = document.getElementById("sourceLanguage").value;
    const target = document.getElementById("targetLanguage").value;

    const output = document.getElementById("outputText");
    const button = document.getElementById("translateBtn");

    if (input.trim() === "") {
        alert("Please enter some text!");
        return;
    }

    if (source === target) {
        output.value = input;
        return;
    }

    button.innerText = "Translating...";
    button.disabled = true;

    try {

        const url =
        `https://api.mymemory.translated.net/get?q=${encodeURIComponent(input)}&langpair=${source}|${target}`;

        const response = await fetch(url);
        const data = await response.json();

        if (data.responseStatus !== 200) {
            throw new Error("Translation failed");
        }

        output.value = data.responseData.translatedText;

    } catch (error) {

        output.value = "Translation failed. Please check your internet and try again.";

    } finally {

        button.innerText = "Translate Now";
        button.disabled = false;

    }
}


function copyText() {

    const output = document.getElementById("outputText");

    if (output.value.trim() === "") {
        alert("Nothing to copy!");
        return;
    }

    navigator.clipboard.writeText(output.value)
        .then(() => alert("Translation copied successfully!"))
        .catch(() => alert("Unable to copy text."));

}
document.addEventListener(
    "DOMContentLoaded",
    function () {

        console.log(
            "Amazon Clone JavaScript loaded successfully."
        );


        // Automatically hide flash messages

        const messages =
            document.querySelectorAll(
                ".message"
            );


        messages.forEach(
            function (message) {

                setTimeout(
                    function () {

                        message.style.transition =
                            "opacity 0.5s";

                        message.style.opacity =
                            "0";

                        setTimeout(
                            function () {

                                message.remove();

                            },
                            500
                        );

                    },
                    3000
                );

            }
        );

    }
);
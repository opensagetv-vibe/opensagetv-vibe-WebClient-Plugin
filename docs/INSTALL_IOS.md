# Add SageTV Vibe to an iPhone Home Screen

1. In Safari, load your server's `/SageTVWebPlayer/miniclient.html` and sign in.
   Use an address that the phone can reach wherever you intend to watch.
2. Tap **Share** and **Add to Home Screen**. Keep **SageTV Vibe** as the name,
   enable **Open as Web App** if offered, then tap **Add**.
3. Open the new icon. The app still requires your SageTV server and login.

![Vibe Home Screen icon preview](../src/main/webapp/public/icons/apple-touch-icon.png)

Safari fetches the icon and app manifest from `/SageTVWebPlayer/public/`.
These public files contain only artwork and metadata; SageTV pages, APIs,
recordings and credentials remain protected. If the preview is a generic
letter, finish loading the authenticated MiniClient page before opening Share.
After an update, remove the old Home Screen shortcut, reload the page in
Safari, then add it again. Removing the shortcut does not affect recordings.
Avoid clearing all Safari website data just to refresh an icon; it can remove
saved preferences and sign-ins for other sites. Do not put credentials in the URL.

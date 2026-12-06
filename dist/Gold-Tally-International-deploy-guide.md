# Gold Tally International: launch guide (Netlify + Namecheap)

Primary address: **https://www.goldtallyinternational.com**
Time needed: about 30 minutes of work, then up to 48 hours for DNS to spread worldwide (usually much less).

---

## Step 1. Put the site on Netlify (5 minutes)
1. Unzip **Gold-Tally-International-site.zip** on your computer.
2. Log in at app.netlify.com. Click **Add new project > Deploy manually**.
3. Drag the unzipped folder onto the page. Netlify gives the site a temporary address such as `random-name-123.netlify.app`.
4. Rename it: **Project configuration > General > Change project name** to `goldtallyinternational`. Your Netlify address becomes `goldtallyinternational.netlify.app`. You will need this name in Step 3.
5. Open that address and check the site works. Live gold prices should show with a green "Live" badge.

## Step 2. Turn on forms (2 minutes)
1. In Netlify: **Forms > Enable form detection**.
2. Drag the same folder in again (**Deploys > drag and drop**) so Netlify registers the forms: `price-alerts` and `contact`.
3. **Forms > Form notifications > Add notification > Email notification**: send new submissions to your own inbox.

## Step 3. Connect the domain at Namecheap (10 minutes)

### 3a. Tell Netlify about the domain
1. Netlify: **Domain management > Add a domain** and enter `www.goldtallyinternational.com`. Click through and choose to keep DNS at your registrar (do not switch to Netlify DNS).
2. Also add `goldtallyinternational.com`.
3. Set **www.goldtallyinternational.com** as the **primary domain**. Netlify then sends visitors from the bare domain to www automatically.

### 3b. Add the records at Namecheap
1. Log in at namecheap.com > **Domain List** > **Manage** next to goldtallyinternational.com.
2. On the **Domain** tab, under **Nameservers**, make sure it says **Namecheap BasicDNS**.
3. Open the **Advanced DNS** tab.
4. **Delete** the default records Namecheap adds to new domains:
   - the `CNAME` record for `www` pointing to `parkingpage.namecheap.com`
   - any `URL Redirect Record` for `@`
5. Add these two records with **Add New Record**:

| Type | Host | Value | TTL |
|---|---|---|---|
| ALIAS Record | `@` | `apex-loadbalancer.netlify.com` | Automatic |
| CNAME Record | `www` | `goldtallyinternational.netlify.app` | Automatic |

If you ever see a message that the ALIAS record cannot be saved, use this instead of the ALIAS line:

| Type | Host | Value | TTL |
|---|---|---|---|
| A Record | `@` | `75.2.60.5` | Automatic |

6. Click the green tick to save each record.

### 3c. Switch on HTTPS
1. Back in Netlify: **Domain management**. Wait until both domains show as verified (often 10 to 60 minutes).
2. Under **HTTPS**, click **Verify DNS configuration**, then **Provision certificate**.
3. Visit https://www.goldtallyinternational.com and http://goldtallyinternational.com. Both should land on the secure www address.

## Step 4. Email at your domain (10 minutes, free)
The site shows **hello@goldtallyinternational.com**. The quickest free option is Namecheap email forwarding:
1. Namecheap > Manage > **Domain** tab > **Redirect Email** (if it is hidden, set **Mail Settings** on the Advanced DNS tab to **Email Forwarding** first).
2. Add forwards: `hello` → your personal inbox, and `alerts` → your personal inbox.

This receives mail. When you start sending alert emails later, set up the sending domain with your email provider (Resend, Postmark or Brevo). It will give you SPF and DKIM records to add in **Advanced DNS** the same way.

## Step 5. Google and Bing (10 minutes)
1. **Google Search Console** (search.google.com/search-console): **Add property > Domain** > `goldtallyinternational.com`. Google shows a TXT value.
2. Namecheap > **Advanced DNS > Add New Record**: Type **TXT Record**, Host `@`, Value = the text Google gave you. Save, then click **Verify** in Search Console (can take a few minutes).
3. In Search Console: **Sitemaps** > enter `sitemap.xml` > Submit.
4. **URL inspection**: request indexing for the home page, `/gold-price/`, the 7 karat pages (`/gold-price/22k/` and so on) and the 8 tools.
5. **Bing Webmaster Tools** (bing.com/webmasters): sign in and choose **Import from Google Search Console**.
6. **IndexNow** (Bing, Yandex, Seznam and Naver at once): the key file `e10b2b1eec46931d0d08e2c29e04b2d0.txt` is already in the site. After each deploy, run this from a Mac or Linux terminal:

```
curl -X POST https://api.indexnow.org/indexnow -H "Content-Type: application/json" -d "{\"host\":\"www.goldtallyinternational.com\",\"key\":\"e10b2b1eec46931d0d08e2c29e04b2d0\",\"urlList\":[$(curl -s https://www.goldtallyinternational.com/sitemap.xml | grep -o '<loc>[^<]*' | sed 's/<loc>/"/;s/$/"/' | paste -sd, -)]}"
```

## Step 6. Final checks
- [ ] https://www.goldtallyinternational.com loads with the padlock
- [ ] The bare domain and http:// both redirect to https://www.
- [ ] Prices show the green **Live** badge and today's time
- [ ] Change currency in the header: every price updates
- [ ] Send a test from the contact form and receive the notification
- [ ] Share the home page link on WhatsApp: the preview shows the logo image

## What is already running, and what costs money
| Item | Status | Cost |
|---|---|---|
| Hosting, forms (Netlify) | Ready | Free plan |
| Live gold and silver prices (xaus.com) | Built in | Free |
| Currency rates (ExchangeRate-API) | Built in, credit link shown on site | Free |
| Domain (Namecheap) | Registered | Yearly renewal |
| Alert confirmation emails | Code ready, needs an email provider and a Git or CLI deploy | Free tiers available |
| Paid price feed (optional upgrade) | Code ready | From about $20 a month |

## Later: alert emails and automatic publishing
Netlify Functions (live alert emails, the optional paid feed) do not deploy with drag and drop. When you are ready:
1. Connect GitHub to Claude (claude.ai settings) and to Netlify (**Add new project > Import an existing project**).
2. Add the environment variables in Netlify: `EMAIL_PROVIDER`, `EMAIL_API_KEY`, `EMAIL_FROM`.
3. From then on, every change committed to GitHub deploys automatically, and Claude can publish new pages and fixes directly.

## Where to change things
- Price source settings: `assets/js/config.js`
- Author byline: currently "Gold Tally International Editorial Team"
- Contact address shown on the site: hello@goldtallyinternational.com

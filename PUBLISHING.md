# Publish this project on GitHub Pages

1. Sign in to GitHub.
2. Create a **new public repository**. Give it a name such as `shipment-summary`.
3. Open the repository.
4. Upload these five files directly to the repository's top level:
   - `index.html`
   - `shipment_summary.py`
   - `orders.csv`
   - `README.md`
   - `PUBLISHING.md`
5. Check that the files are visible on the repository's main page and are not inside a subfolder.
6. Open **Settings**.
7. In the left menu, open **Pages**.
8. Under **Build and deployment**, choose **Deploy from a branch**.
9. Set the branch to **main**.
10. Set the folder to **/ (root)**.
11. Click **Save**.
12. Wait for GitHub Pages to publish the site. Return to the Pages settings and open the website link shown there.

## Troubleshooting

### A project file is missing

Check that all five files are uploaded and that `index.html`, `shipment_summary.py`, and `orders.csv` are together at the top level of the repository. Check spelling and capitalization. The browser fetches the two data files by their exact plain names.

### My changes do not appear yet

Save and commit your changes to the `main` branch. Wait a few minutes for GitHub Pages to rebuild, then refresh the page. If an older copy still appears, do a hard refresh or open the page in a private/incognito window.

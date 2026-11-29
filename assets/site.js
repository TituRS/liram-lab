// Mobile navigation uses native <details>, so it works without JavaScript too.
const navigation = document.querySelector('.nav-container');
const smallScreen = window.matchMedia('(max-width: 1100px)');
function adaptNavigation() { navigation.open = !smallScreen.matches; }
adaptNavigation();
smallScreen.addEventListener('change', adaptNavigation);

// The complete bibliography stays visible if JavaScript is unavailable.
const search = document.querySelector('#publication-search');
if (search) {
  const entries = [...document.querySelectorAll('.page-publications .content-section > p, .page-publications .content-section > ol > li')];
  const status = document.querySelector('#publication-status');
  function filterPublications() {
    const query = search.value.trim().toLocaleLowerCase();
    let visible = 0;
    for (const entry of entries) {
      entry.hidden = !entry.textContent.toLocaleLowerCase().includes(query);
      if (!entry.hidden) visible++;
    }
    status.textContent = query ? `${visible} of ${entries.length} publications match.` : `${entries.length} publications. Search by author, title, journal, or year.`;
  }
  search.addEventListener('input', filterPublications);
  filterPublications();
}

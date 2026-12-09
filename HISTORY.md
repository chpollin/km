## feat: remove "Find Similar" functionality

**Commit:** 6b500b9f6e5b7f5cb4f50f49dd78f50918d09bc0
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:42:49

- Remove "Find Similar" button from object details panel
- Delete findSimilar method and helper functions
- Simplify UI to only show "Focus Object" and "View in GAMS" actions

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## fix: improve panel title contrast for better readability

**Commit:** b9de00b49cb4ef8a78147d885631fe118c4efa83
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:41:38

- Change panel-title color from white to dark gray (#1a1a1a)
- Fix layout panel title color to #333 on light background
- Ensure proper contrast on both light and dark backgrounds

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## fix: improve UI usability and click handling

**Commit:** 46693c58dbfdb59a039c27db4221ac5ea7019b54
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:40:22

- Fix object click detection by correcting screenToWorld coordinates
- Make zoom controls smaller and position at top-right (24x24px buttons)
- Move zoom indicator to top-left for better visibility
- Reduce visual clutter with subtle borders and smaller elements
- Fix layout panel slide animation from right edge

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## fix: correct layout panel positioning to prevent canvas overlap

**Commit:** 60ca45c583bbfc0d576ba4b239d81066c53aa880
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:37:32

- Set initial position to right: -180px when closed
- Remove redundant transform on controls-panel-content
- Panel now slides in from right edge without overlapping objects

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## feat: make explorer cards more compact by removing image previews

**Commit:** e607b03fccc4bc2f0f10efb19960d6e56a0c643f
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:34:47

- Remove image previews and placeholders from all card views
- Reduce card sizes significantly (cards: 180x120px, full: 240x160px, thumbnails: 60x60px)
- Replace image areas with text-based information display
- Add wrapText helper function for better text rendering
- Keep type indicator bars for visual categorization
- Maintain image display only in detail panel when clicked

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## feat: implement compact right-side layout controls panel

**Commit:** 70b26f85cdb228584bcb9a754d4f6e562b7c7320
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:31:12

- Move layout controls from bottom-left to right side
- Create tab-based collapsible panel interface
- Reduce control size with icon-only layout buttons
- Simplify grouping options to single dropdown
- Add smooth slide-in/out animation
- Remove old explorer-controls.js, add new explorer-controls-right.js

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## feat: add GAMS source link to object detail panel

**Commit:** 7cace6a4e59df9a30c6d6b7a0a604cb2666fa9a8
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:28:25

- Add "View in GAMS" button linking to original object
- Include CSS styling for new action button
- Direct link to https://gams.uni-graz.at/{identifier}

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## fix: correct GAMS image URL format to IMAGE.1

**Commit:** a2f52d04272fcc2b2f60e9a46c0dc5a488a021fa
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:24:07

- Change from /sdef:TEI/get?mode=view&width=400 to /IMAGE.1
- Direct access to actual image resource on GAMS server

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## feat: add image display in detail panel with lazy loading

**Commit:** 1930984fe6ebc38052722d31f589a1190ef87c8c
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:22:43

- Display GAMS images only when objects are clicked
- Implement lazy loading for performance (400px width)
- Add responsive image styling with max dimensions
- Include error handling for failed image loads
- Single image approach instead of bulk loading 3892 images

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## perf: optimize search to filter objects instead of highlighting

**Commit:** 1674f23257cac0730024b926fbb04b1c58bc1be5
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:15:59

- Change from highlighting to filtering (only render matching objects)
- Much better performance - render only what's needed
- Connect header search input to filter logic
- Add Escape key to clear search
- Reduces render load from 3892 to only matching objects

Performance improvement: ~10x faster search response

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## refactor: clean up redundant UI elements

**Commit:** f0cce98a53d5b90d75c57f4c39b67ea8575d77bb
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:11:28

- Remove Help Overlay (90 lines) - keyboard shortcuts are self-explanatory
- Remove Performance Monitor - not needed for workshop
- Simplify Zoom Indicator - only show value, no "Overview" text
- Clean up initialization script - remove references to deleted elements
- Remove duplicate Main Archive link from help dialog

Result: Cleaner, more focused interface without distractions

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## fix: remove redundant search overlay

**Commit:** 213550d9f6c33063208e7b4ef927efab3eccbd20
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:07:44

- Delete separate search-overlay section
- Search now only in header navigation
- Cleaner DOM structure without duplicates
- Single source of truth for search functionality

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## fix: finalize clean navigation with single Main Archive link

**Commit:** 1899181fa3a913e1302a3d137c550be367a68cdc
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:06:04

- Remove all duplicate Main Archive links (was 3, now 1)
- Add compact search directly in header navigation
- Simple layout: Title | Search | Beta Badge | Main Archive
- Clean, minimal, professional interface

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## fix: clean up Collection Explorer navigation

**Commit:** edf08a21b1f7a7f5f54cc789ff92ceaab986b234
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:04:11

- Remove duplicate Main Archive link
- Simplify header to essential elements only
- Clean title (left) + navigation items (right)
- Compact BETA badge instead of EXPERIMENTAL
- Remove search from header (can be separate control)

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## feat: streamline Collection Explorer navigation and UI

**Commit:** 887bd234c81e50810ec81d0c4f61afd43f57c32f
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 11:01:34

- Integrate search directly into navigation bar
- Simplify header layout (left: title+link, center: search, right: badge)
- Combine minimap and legend into single compact panel (bottom-right)
- Remove redundant stats from header
- Optimize space usage for research workflow

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## fix: finalize UI improvements and navigation

**Commit:** dbd42b654162c0c9996077587f98e917e6b48417
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 10:57:13

- Remove stats from Collection Explorer header
- Add collapsible Layout Controls (default: collapsed)
- Clean navigation with Main Archive link
- Fix controls toggle functionality
- Ensure no overlap between panels

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## fix: UI/UX improvements for Collection Explorer

**Commit:** a13505f0fe2fb1ca759055f601102cdf27085b39
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 10:53:13

- Move Layout Controls panel to bottom-left to avoid overlap
- Simplify color scheme to 2 main categories (blue/orange)
- Update legend with new simplified colors
- Add experimental workshop notice to both interfaces
- Set reasonable zoom limits (0.1x - 3x)
- Switch to light professional theme for controls
- Fix panel positioning and responsiveness

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## feat: integrate enhanced historical metadata into archive interfaces

**Commit:** 23798df13388658e366e8b38f666588a9830ead3
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 10:44:47

- Add metadata extraction system for historical dates (1850-1950)
- Implement two-phase extraction with 100% date coverage
  - 11.7% exact dates from text patterns
  - 88.3% estimated dates using fallback strategies
- Extract object classifications, crime types, and locations
- Update Collection Explorer to use enhanced_objects_v2.json
  - Modify temporal timeline for historical decades
  - Add hierarchical object class categories
  - Color-code objects by primary classification
- Update main interface time filter for historical years
- Both interfaces now load enhanced metadata with fallback

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## update

**Commit:** 33f1e957bb475f53c246bb539dbba39b00ba9335
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 10:05:04


---
## fix: optimize modal layout and data display

**Commit:** f3a3cf3dad634f2b22042858c7b577bf0c2e7957
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 09:55:51

- Reorganize modal layout with 60/40 split for better space usage
- Move downloads and sharing sections below image
- Compact modal sections with reduced spacing
- Fix RDF display (only show for Karteikarten, not Objekte)
- Make modal footer sticky with better visibility
- Reduce section headers and improve visual hierarchy
- Add responsive grid for download links

Note: createdDate shows digitization year (2016), not historical dates

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## refactor: optimize UI for research workflow

**Commit:** d91715282aad54ad43ff0b76d3cfd0530eb444a9
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-09-26 09:46:25

- Remove keyboard shortcuts for cleaner interaction
- Implement dual-range time period slider (1890-2024)
- Reduce header/search/sidebar sizes for better content visibility
- Add image lazy loading with fallback placeholders
- Fix LIDO URLs to use LIDO_SOURCE endpoint
- Integrate Collection Explorer button into header nav
- Add hover zoom for object images
- Implement loading states and error handling
- Compact stats grid layout

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

---
## update

**Commit:** cac7ae15107e0cf74f0751bf8062427dbad42f33
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 19:30:23


---
## Update ReadMe.md

**Commit:** 77f45ebe25e2e18f9fa7f953f102c89f0126e5a9
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 19:24:52


---
## feat: implement dynamic grid layout system with categorical grouping

**Commit:** 19ab404283f88e31956afda1d84c16502cef0a0c
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 19:15:48

- Add comprehensive category extraction system (temporal, crime types, geographic)
- Implement multiple layout algorithms (grid, timeline, radial, clusters)
- Create interactive layout controls panel with real-time switching
- Support hierarchical grouping (primary × secondary dimensions)
- Add smooth transitions between layout configurations
- Maintain all existing functionality (search, zoom, selection)

New files:
- explorer-categories.js: Extract and manage object categories
- explorer-layouts.js: Grid positioning and layout algorithms
- explorer-controls.js: UI controls for layout switching

Updated files:
- collection-explorer.html: Add new scripts and help documentation
- explorer-core.js: Initialize layout systems and integrate managers

Transforms spatial visualization from arbitrary positioning to semantically
meaningful arrangements, enabling researchers to visually explore patterns
across 3,892 objects by time periods, object types, and other categories.

---
## Update ReadMe.md

**Commit:** fb99c866c229ee1c1210ce6eab0e7a57d776f54e
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 18:33:02


---
## remove view mode buttons, keep default clustered layout only

**Commit:** 4524eaa9dd613d1d5e4898fbc4db9f0216f594eb
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 18:20:33


---
## remove data quality indicators and simplify object coloring

**Commit:** 03f46d30a8dd9e8e59fae8b9ec5cd0fe2c5fb045
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 18:15:37

Removes completeness calculations, quality-based color variations,
and related UI elements. Objects now display with consistent
type-based colors (green/orange) only."

---
## update

**Commit:** 5185f48c1f3c64a5ced3c474f58dec41697e74d9
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 17:59:45


---
## update

**Commit:** 9dab499193c5e14f23ff8605d06d2e5ae5bba5f8
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 17:17:58


---
## Add spatial visualization Collection Explorer interface

**Commit:** ffa21ae112ca890b2a2daf2d6a1b09e188cfb1f8
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 16:47:27

git add collection-explorer.html explorer-styles.css explorer-core.js explorer-spatial.js explorer-ui.js
git commit -m "feat: Add spatial visualization Collection Explorer interface

Implement comprehensive collection explorer with semantic zoom navigation for 3,892 archive objects.

🗺️ Core Features:
- 5-level semantic zoom (dots → chips → thumbnails → cards → full details)
- Spatial positioning algorithms (clustered, temporal, similarity-based)
- Real-time search with visual highlighting and result clustering
- Smooth canvas-based rendering with 60 FPS performance target
- QuadTree spatial indexing for efficient viewport culling

🎯 User Experience:
- Intuitive mouse/touch navigation (pan, zoom, select objects)
- Comprehensive keyboard shortcuts and accessibility support
- Responsive design for desktop, tablet, and mobile devices
- Interactive minimap and legend for orientation
- Detailed object information panel with metadata display

⚡ Performance Optimizations:
- Canvas 2D rendering with high-DPI support
- Viewport culling renders only visible objects
- Spatial indexing for O(log n) object lookup
- Smooth animations with easing and momentum
- Memory-efficient data structures and cleanup

📱 Technical Implementation:
- Modular architecture: Core engine, Spatial manager, UI manager
- Progressive enhancement with graceful fallbacks
- CORS-friendly with mock data fallback for local testing
- Integration with existing km_archive data structure
- Museum-themed design consistent with main interface

🔍 Research Applications:
- Serendipitous discovery through visual exploration
- Pattern recognition across collection types and completeness
- Contextual relationships between objects via spatial proximity
- Multiple view modes for different research approaches

Files Added:
- collection-explorer.html: Main interface with semantic HTML
- explorer-styles.css: Complete styling system (~750 lines)
- explorer-core.js: Rendering engine and data management (~750 lines)
- explorer-spatial.js: Positioning algorithms and zoom logic (~700 lines)
- explorer-ui.js: Event handling and user interactions (~750 lines)

Usage: Open collection-explorer.html in browser or serve via HTTP server
Demo: Works with mock data for immediate testing, loads real data when available

Addresses research goal of transforming static archive into explorable visual space
enabling intuitive browsing and discovery of Hans Gross Kriminalmuseum collection."

---
## fix: resolve XPath predicate errors in LIDO parser

**Commit:** f8762c52dec0f1f1736909e168938c19e93f715d
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 14:55:24

- Replace complex XPath predicates with simple element selection + manual filtering
- Fix 'invalid predicate' SyntaxError in Python ElementTree parser
- Change from './/lido:event[lido:eventType/lido:term="Digitalisierung"]' to './/lido:event' + manual type checking
- Add event type prioritization (Digitization > Restoration > Creation)
- Maintain same date extraction functionality without parsing errors

Results: 100% successful extraction of 3,892 objects
- Titles: 3,892/3,892 (100%)
- Descriptions: 3,892/3,892 (100%)
- Dates: 3,892/3,892 (100%)
- Images: 3,881/3,892 (99.7%)
- Full-text: 2,305/3,892 (59.2%)

Fixes: XPath syntax errors causing LIDO parsing failures
Resolves: Complete metadata extraction for web interface"

---
## enhanced TEI/LIDO parser with full-text extraction

**Commit:** 7ebd082dfdb7747895eb2078bec6c78f04f509a6
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 13:17:03

- Add sophisticated XML parsing for Hans Gross archive objects
- Extract structured metadata from TEI criminal case records (titles, suspects, crimes, courts)
- Parse LIDO museum objects with materials, dimensions, conditions
- Implement full-text extraction from Karteikarten for comprehensive search
- Add debug XML output and quality assessment reporting
- Resolve 'Untitled Object' issue with robust fallback strategies

Parsing improvements:
- TEI: Extract criminal case details, suspect info, court data
- LIDO: Extract object types, materials, measurements, conditions
- Full-text: Complete text extraction for search functionality
- Debug: XML samples and extraction statistics

Output: Rich metadata with titles, descriptions, dates, and searchable full-text
Fixes: Missing titles/descriptions in web interface"

---
## simplify filter system and enhance UX

**Commit:** b86ff1064f5b2af811fdcf39fd9d7d01f84c2878
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 12:57:49

- Remove unnecessary availability filters (Has Image, TEI/LIDO, RDF)
- Streamline filter interface to essential Object Type and Sort options
- Enhance console logging with emoji indicators for better debugging
- Add getArchiveAnalysis() method for comprehensive app state inspection
- Improve error handling with toast notification integration
- Clean up filter-related JavaScript logic and event handlers
- Maintain all core functionality while reducing UI complexity

---
## update

**Commit:** fdda759699930ebd2f0f0b5376dcf4ec29b58139
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 12:29:12


---
## refactor: implement modular JavaScript architecture

**Commit:** 2a31355be3ecb8855ea95f3d7f391a560730f16f
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 11:54:21

- Split monolithic app.js into 3 modules: utils.js, components.js, app.js
- Move helper functions to utils.js (URLs, text processing, validation)
- Extract UI components to components.js (cards, modal, event handlers)
- Retain core application logic in app.js (state, data loading, coordination)
- Update index.html script loading order for proper dependencies
- Add citation generation and clipboard functionality
- Improve code maintainability and separation of concerns

---
## Update CLAUDE-1.md

**Commit:** 513dd44fe25826e0fb1a688b3a8ac4dd5d3239ef
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 11:43:47


---
## implement modal dialog system for object

**Commit:** a9dc361ce2f9b6e450e7bc7e81b479e2dd3d5b06
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 11:43:34

- Add complete modal dialog with object metadata display
- Implement image viewing with GAMS URL integration
- Add dynamic download links generation (Image, TEI, LIDO, RDF)
- Include keyboard navigation (ESC close, arrow keys for object navigation)
- Add modal event handlers and focus management
- Implement previous/next object navigation within filtered results
- Add proper accessibility attributes and ARIA support
- Include error handling for missing images and data

---
## correct GAMS image URL format

**Commit:** f172648e87d7234d62df0c5a889e91b893a0da07
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 11:33:02

- Fix getImageUrl() to strip 'info:fedora/' prefix from pid
- Change from: gams.uni-graz.at/info:fedora/o:km.5/IMAGE.1
- Change to: gams.uni-graz.at/o:km.5/IMAGE.1
- Images now load correctly in object cards

---
## implement object cards and pagination

**Commit:** 5d599ec8d3c623c9a5f57fbe002eebf75b402fa1
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 11:15:52

- Add object card rendering with images, titles, descriptions
- Implement pagination (24 items/page) with navigation controls
- Add interactive elements: click handlers, keyboard navigation
- Include availability indicators (IMG/SRC/RDF status)
- Add toast notification system for user feedback
- Improve search with debounced input and clear button
- Handle image fallbacks and GAMS URL construction
- Add empty state handling and error management

---
## update

**Commit:** 047f82128b5239f07c99be763e7e999c268fbc6c
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 11:09:24


---
## Initialize Hans Gross Museum archive research tool

**Commit:** 324dcb7d4fe33928c17f5a63eb6918f4237fc0c3
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 11:03:22

- Add complete data loading system for 3,892 objects (1,657 Karteikarten + 2,235 Objekte)
- Implement museum-inspired design with orange branding (#e65100)
- Create responsive SPA with statistics dashboard and basic search
- Add comprehensive console analytics for data insights
- Establish WCAG 2.1 AA accessible foundation
- Ready for GitHub Pages deployment with minimal dependencies

---
## Update the Gitignore file and add the data (excluding images); index.html and css

**Commit:** c4087bf8082631bf0e82a11ce3c435c63a679603
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 10:34:47


---
## add agent prompt

**Commit:** a2abc13b426a8fce7140546f62e9e6b298cfa264
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 07:30:44


---
## fix: skip RDF downloads for LIDO objects (objekte)

**Commit:** ea228a0b8a94047f579692ab12626e2d9618fe92
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 07:07:09

- Only download RDF for TEI objects (karteikarten)
- Remove objekte/rdf directory creation
- Add explicit object type detection logic

---
## init

**Commit:** e9e67999ae24e35d45fdd36fd1a238db45932ce8
**Author:** Christopher Pollin <christopher.pollin@uni-graz.at>
**Date:** 2025-07-29 07:01:03


---
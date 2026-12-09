<?php
/**
 * KK Aurora Theme Functions
 *
 * @package KK_Aurora
 * @since 1.0.0
 */

declare(strict_types=1);

namespace KK_Aurora;

// Prevent direct access
if (!defined('ABSPATH')) {
    exit;
}

/**
 * Theme version for cache busting
 */
define('KK_AURORA_VERSION', '1.7.6');

require_once get_template_directory() . '/inc/seo-title.php';
require_once get_template_directory() . '/inc/seo-meta-rest.php';

/**
 * Suppress the core block-template skip link.
 *
 * Core injects a generic `#wp-skip-link` that targets the first content
 * container it can find. The theme ships its own `.skip-link` in
 * `parts/header.html` pointing at the real `#aurora-main` landmark, so
 * removing the core one avoids two competing "Skip to content" links.
 *
 * @since 1.4.4
 */
function remove_core_skip_link(): void {
    // WordPress 6.4+.
    remove_action('wp_enqueue_scripts', 'wp_enqueue_block_template_skip_link');
    // WordPress 6.2–6.3.
    remove_action('wp_footer', 'the_block_template_skip_link');
}
add_action('init', __NAMESPACE__ . '\\remove_core_skip_link');

/**
 * Theme setup
 */
function theme_setup(): void {
    // Add theme support
    add_theme_support('title-tag');
    add_theme_support('wp-block-styles');
    add_theme_support('editor-styles');
    add_theme_support('responsive-embeds');
    add_theme_support('html5', [
        'comment-list',
        'comment-form',
        'search-form',
        'gallery',
        'caption',
        'style',
        'script',
    ]);
    
    // Custom logo
    add_theme_support('custom-logo', [
        'height'      => 100,
        'width'       => 400,
        'flex-height' => true,
        'flex-width'  => true,
    ]);
    
    // Add editor styles — load the full CSS stack for block-editor parity
    // The editor canvas now gets the same layered CSS as the front end (issue #476)
    add_editor_style('style.css');
    add_editor_style('assets/css/02-tokens.css');
    add_editor_style('assets/css/04-primitives.css');
    add_editor_style('assets/css/typography-refined.css');
    add_editor_style('assets/css/animations.css');
    add_editor_style('assets/css/bleeding-edge.css');
    add_editor_style('assets/css/revive-port.css');
    add_editor_style('assets/css/editor.css');
    add_editor_style('assets/css/journal.css');
}
add_action('after_setup_theme', __NAMESPACE__ . '\\theme_setup');

/**
 * Enqueue frontend styles and scripts
 */
function enqueue_assets(): void {
    // style.css carries the @layer order declaration (reset, tokens, base,
    // primitives, components, patterns, utilities, overrides) and wraps its own
    // rules in @layer components. It must load before every other sheet so the
    // layer order is established first (#474). Every handle below declares an
    // explicit dependency on it rather than relying on registration order.
    wp_enqueue_style(
        'kk-aurora-style',
        get_stylesheet_uri(),
        [],
        KK_AURORA_VERSION
    );

    // Semantic --kk-* token aliases over theme.json presets (@layer tokens).
    wp_enqueue_style(
        'kk-aurora-tokens',
        get_theme_file_uri('assets/css/02-tokens.css'),
        ['kk-aurora-style'],
        KK_AURORA_VERSION
    );

    // Component primitives (button, card, media, badge, kicker, prose, focus ring, surface)
    wp_enqueue_style(
        'kk-aurora-primitives',
        get_theme_file_uri('assets/css/04-primitives.css'),
        ['kk-aurora-style', 'kk-aurora-tokens'],
        KK_AURORA_VERSION
    );

    // Refined typography
    wp_enqueue_style(
        'kk-aurora-typography',
        get_theme_file_uri('assets/css/typography-refined.css'),
        ['kk-aurora-style'],
        KK_AURORA_VERSION
    );

    // Custom animations CSS
    wp_enqueue_style(
        'kk-aurora-animations',
        get_theme_file_uri('assets/css/animations.css'),
        ['kk-aurora-style'],
        KK_AURORA_VERSION
    );

    // Bleeding edge CSS (progressive enhancement)
    wp_enqueue_style(
        'kk-aurora-bleeding-edge',
        get_theme_file_uri('assets/css/bleeding-edge.css'),
        ['kk-aurora-style'],
        KK_AURORA_VERSION
    );

    // Revive cream/ink brand layer (loads last among the layered theme sheets)
    wp_enqueue_style(
        'kk-aurora-revive-port',
        get_theme_file_uri('assets/css/revive-port.css'),
        ['kk-aurora-style', 'kk-aurora-tokens', 'kk-aurora-primitives', 'kk-aurora-typography', 'kk-aurora-animations', 'kk-aurora-bleeding-edge'],
        KK_AURORA_VERSION
    );

    // Late, UNLAYERED overrides (plan §2.4). Depends on WP's `global-styles` so
    // it prints after `global-styles-inline-css`; unlayered + last means a rule
    // here beats both the layered theme CSS and theme.json's generated styles
    // without `!important`. Empty at scaffold time — rules are added only in
    // response to the pixel-diff gate (#473).
    wp_enqueue_style(
        'kk-aurora-late',
        get_theme_file_uri('assets/css/09-late.css'),
        ['kk-aurora-revive-port', 'global-styles'],
        KK_AURORA_VERSION
    );

    if (is_journal()) {
        wp_enqueue_style(
            'kk-aurora-journal',
            get_theme_file_uri('assets/css/journal.css'),
            ['kk-aurora-late'],
            KK_AURORA_VERSION
        );
    }

    // Theme JavaScript (deferred)
    wp_enqueue_script(
        'kk-aurora-theme',
        get_theme_file_uri('assets/js/theme.js'),
        [],
        KK_AURORA_VERSION,
        [
            'strategy' => 'defer',
            'in_footer' => true,
        ]
    );

    // Micro-interactions (no dependencies, vanilla JS)
    if (!is_journal()) {
        wp_enqueue_script(
            'kk-aurora-micro',
            get_theme_file_uri('assets/js/micro-interactions.js'),
            [],
            KK_AURORA_VERSION,
            [
                'strategy' => 'defer',
                'in_footer' => true,
            ]
        );
    }
}
add_action('wp_enqueue_scripts', __NAMESPACE__ . '\\enqueue_assets');

/**
 * Load the marquee board flip animation only on a front page that renders a board.
 *
 * Block themes render the template before wp_head(), so a script enqueued here
 * still prints. Matching rendered markup rather than a template file keeps this
 * correct when a saved front-page template overrides the theme file. Board
 * cells are pre-rendered, so the script is progressive enhancement; single and
 * archive marquee_board views take their assets from the kk-marquee-board plugin.
 */
function enqueue_marquee_for_rendered_board(string $block_content): string {
    if (is_front_page() && str_contains($block_content, 'kkm-board')) {
        wp_enqueue_script(
            'kk-aurora-marquee',
            get_theme_file_uri('assets/js/marquee.js'),
            [],
            KK_AURORA_VERSION,
            [
                'strategy' => 'defer',
                'in_footer' => true,
            ]
        );
    }

    return $block_content;
}
add_filter('render_block', __NAMESPACE__ . '\\enqueue_marquee_for_rendered_board');

/**
 * Enqueue editor assets
 */
function enqueue_editor_assets(): void {
    wp_enqueue_style(
        'kk-aurora-editor',
        get_theme_file_uri('assets/css/editor.css'),
        [],
        KK_AURORA_VERSION
    );
}
add_action('enqueue_block_editor_assets', __NAMESPACE__ . '\\enqueue_editor_assets');

/**
 * Register block patterns
 */
function register_block_patterns(): void {
    // Register pattern category
    register_block_pattern_category(
        'kk-aurora',
        ['label' => __('KK Aurora', 'kk-aurora')]
    );
    
    register_block_pattern_category(
        'kk-aurora-hero',
        ['label' => __('Heroes', 'kk-aurora')]
    );
    
    register_block_pattern_category(
        'kk-aurora-cards',
        ['label' => __('Cards', 'kk-aurora')]
    );
    
    register_block_pattern_category(
        'kk-aurora-cta',
        ['label' => __('Call to Action', 'kk-aurora')]
    );

    register_block_pattern_category(
        'kk-aurora-article',
        ['label' => __('Article Modules', 'kk-aurora')]
    );

    register_block_pattern_category(
        'kk-aurora-media',
        ['label' => __('Media & Galleries', 'kk-aurora')]
    );
}
add_action('init', __NAMESPACE__ . '\\register_block_patterns');

/**
 * Register block styles
 */
function register_block_styles(): void {
    // Button styles
    register_block_style('core/button', [
        'name'  => 'aurora-primary',
        'label' => __('Aurora Primary', 'kk-aurora'),
    ]);
    
    register_block_style('core/button', [
        'name'  => 'aurora-ghost',
        'label' => __('Aurora Ghost', 'kk-aurora'),
    ]);
    
    // Group/container styles
    register_block_style('core/group', [
        'name'  => 'aurora-card',
        'label' => __('Aurora Card', 'kk-aurora'),
    ]);
    
    register_block_style('core/group', [
        'name'  => 'aurora-glass',
        'label' => __('Aurora Glass', 'kk-aurora'),
    ]);
    
    // Cover styles
    register_block_style('core/cover', [
        'name'  => 'aurora-hero',
        'label' => __('Aurora Hero', 'kk-aurora'),
    ]);

    register_block_style('core/paragraph', [
        'name'  => 'lead',
        'label' => __('Lead', 'kk-aurora'),
    ]);

    $quote_styles = [
        'callout'        => __('Callout', 'kk-aurora'),
        'callout-blue'   => __('Callout Blue', 'kk-aurora'),
        'callout-green'  => __('Callout Green', 'kk-aurora'),
        'callout-yellow' => __('Callout Yellow', 'kk-aurora'),
        'callout-red'    => __('Callout Red', 'kk-aurora'),
        'callout-gray'   => __('Callout Gray', 'kk-aurora'),
        'callout-purple' => __('Callout Purple', 'kk-aurora'),
    ];

    foreach ($quote_styles as $name => $label) {
        register_block_style('core/quote', [
            'name'  => $name,
            'label' => $label,
        ]);
    }

    register_block_style('core/group', [
        'name'  => 'bookmark',
        'label' => __('Bookmark', 'kk-aurora'),
    ]);

    register_block_style('core/group', [
        'name'  => 'aurora-source-trail',
        'label' => __('Source Trail', 'kk-aurora'),
    ]);

    register_block_style('core/group', [
        'name'  => 'aurora-article-aside',
        'label' => __('Article Aside', 'kk-aurora'),
    ]);

    register_block_style('core/pullquote', [
        'name'  => 'aurora-pullquote',
        'label' => __('Aurora Pullquote', 'kk-aurora'),
    ]);
}
add_action('init', __NAMESPACE__ . '\\register_block_styles');

/**
 * Keep Aurora's browser titles aligned with the keynote-first positioning.
 *
 * SEO plugins can still override titles, but the theme fallback should not
 * inherit the old "Generative AI Tools & Techniques" site identity.
 *
 * @param array<string, string> $title Document title parts.
 * @return array<string, string>
 */
function filter_document_title_parts(array $title): array {
    // Front page keeps the full descriptor for SEO; inner pages take a short
    // tail so the post title survives SERP truncation (#756).
    $front_page_descriptor = 'Kris Krüg | AI Keynote Speaker & Creative Technologist';
    $site_suffix           = 'Kris Krüg';

    unset($title['tagline']);

    if (is_front_page()) {
        $title['title'] = $front_page_descriptor;
        unset($title['site']);
        return $title;
    }

    $title['site'] = $site_suffix;

    return $title;
}
add_filter('document_title_parts', __NAMESPACE__ . '\\filter_document_title_parts');

function filter_document_title_separator(string $separator): string {
    return '|';
}
add_filter('document_title_separator', __NAMESPACE__ . '\\filter_document_title_separator');

function is_journal(): bool {
    return is_home() || is_singular('post') || is_category() || is_tag() || is_date() || is_author() || is_search();
}

function body_classes(array $classes): array {
    // Add aurora class for styling hooks
    $classes[] = 'aurora-theme';
    if (is_journal()) {
        $classes[] = 'aurora-journal-page';
    }
    
    // Add reduced motion class if preference detected via JS
    // This is also handled in CSS with @media query
    
    return $classes;
}
add_filter('body_class', __NAMESPACE__ . '\\body_classes');

/**
 * Preload critical fonts (Revive 1.4.x: Space Grotesk + DM Sans)
 */
function preload_fonts(): void {
    ?>
    <link rel="preload" href="<?php echo esc_url(get_theme_file_uri('assets/fonts/SpaceGrotesk-Variable.woff2')); ?>" as="font" type="font/woff2" crossorigin>
    <link rel="preload" href="<?php echo esc_url(get_theme_file_uri('assets/fonts/DMSans-Variable.woff2')); ?>" as="font" type="font/woff2" crossorigin<?php echo is_front_page() ? ' media="(min-width: 768px)"' : ''; ?>>
    <?php
}
add_action('wp_head', __NAMESPACE__ . '\\preload_fonts', 1);

/**
 * Browser chrome meta — must match cream/ink surfaces (not legacy dark Aurora).
 */
function theme_color_meta(): void {
    ?>
    <meta name="theme-color" content="#efe6d2">
    <meta name="color-scheme" content="light">
    <?php
}
add_action('wp_head', __NAMESPACE__ . '\\theme_color_meta', 2);

/**
 * Remove WordPress emoji scripts for performance
 */
function disable_emojis(): void {
    remove_action('wp_head', 'print_emoji_detection_script', 7);
    remove_action('admin_print_scripts', 'print_emoji_detection_script');
    remove_action('wp_print_styles', 'print_emoji_styles');
    remove_action('admin_print_styles', 'print_emoji_styles');
    remove_filter('the_content_feed', 'wp_staticize_emoji');
    remove_filter('comment_text_rss', 'wp_staticize_emoji');
    remove_filter('wp_mail', 'wp_staticize_emoji_for_email');
}
add_action('init', __NAMESPACE__ . '\\disable_emojis');

/**
 * Article dek: render the single-post excerpt block ONLY when the author wrote a
 * manual excerpt. Replaces the old hardcoded "proof trail" line — per-post control,
 * blank by default (no auto-generated filler).
 */
function manual_excerpt_dek_only(string $block_content, array $block): string {
    if (($block['blockName'] ?? '') === 'core/post-excerpt'
        && str_contains($block['attrs']['className'] ?? '', 'aurora-journal-dek')
        && is_singular('post')
        && ! has_excerpt(get_the_ID())) {
        return '';
    }
    return $block_content;
}
add_filter('render_block', __NAMESPACE__ . '\\manual_excerpt_dek_only', 10, 2);

function enhance_search_block_accessibility(string $block_content, array $block): string {
    if (($block['blockName'] ?? '') !== 'core/search') {
        return $block_content;
    }

    $attrs = isset($block['attrs']) && is_array($block['attrs']) ? $block['attrs'] : [];
    $label = isset($attrs['label']) ? trim(wp_strip_all_tags((string) $attrs['label'])) : '';
    if ($label === '') {
        $label = __('Search kriskrug.co', 'kk-aurora');
    }

    $processor = new \WP_HTML_Tag_Processor($block_content);

    if ($processor->next_tag('form')) {
        $processor->set_attribute('role', 'search');
        $processor->set_attribute('aria-label', $label);
    }

    if ($processor->next_tag('input')) {
        $input_type = strtolower((string) $processor->get_attribute('type'));
        $input_name = (string) $processor->get_attribute('name');

        if ($input_type === 'search' || $input_name === 's') {
            $processor->set_attribute('aria-label', $label);
        }
    }

    if ($processor->next_tag('button')) {
        $processor->set_attribute('aria-label', __('Submit search', 'kk-aurora'));
    }

    return $processor->get_updated_html();
}
add_filter('render_block', __NAMESPACE__ . '\\enhance_search_block_accessibility', 10, 2);

/**
 * Keep the public Writing label on the canonical posts archive URL.
 */
function redirect_writing_archive_alias(): void {
    if (is_admin() || wp_doing_ajax() || wp_doing_cron()) {
        return;
    }

    if (defined('REST_REQUEST') && REST_REQUEST) {
        return;
    }

    $request_uri = isset($_SERVER['REQUEST_URI']) ? sanitize_text_field(wp_unslash((string) $_SERVER['REQUEST_URI'])) : '';
    $request_path = trim((string) wp_parse_url($request_uri, PHP_URL_PATH), '/');
    if ($request_path !== 'writing') {
        return;
    }

    $method = isset($_SERVER['REQUEST_METHOD']) ? strtoupper(sanitize_key(wp_unslash((string) $_SERVER['REQUEST_METHOD']))) : 'GET';
    if (!in_array($method, ['GET', 'HEAD'], true)) {
        return;
    }

    wp_safe_redirect(home_url('/blog/'), 301, 'KK Aurora');
    exit;
}
add_action('template_redirect', __NAMESPACE__ . '\\redirect_writing_archive_alias', 1);

/**
 * Redirect the legacy /projects path to the canonical Work page permalink.
 */
function redirect_legacy_projects_path(): void {
    if (is_admin() || wp_doing_ajax() || wp_doing_cron()) {
        return;
    }

    if (defined('REST_REQUEST') && REST_REQUEST) {
        return;
    }

    $request_uri = isset($_SERVER['REQUEST_URI']) ? sanitize_text_field(wp_unslash((string) $_SERVER['REQUEST_URI'])) : '';
    $request_path = trim((string) wp_parse_url($request_uri, PHP_URL_PATH), '/');
    if ($request_path !== 'projects') {
        return;
    }

    $method = isset($_SERVER['REQUEST_METHOD']) ? strtoupper(sanitize_key(wp_unslash((string) $_SERVER['REQUEST_METHOD']))) : 'GET';
    if (!in_array($method, ['GET', 'HEAD'], true)) {
        return;
    }

    $target_url = home_url('/recent-projects-include/');
    $work_page = get_page_by_path('recent-projects-include');
    if (!$work_page instanceof \WP_Post) {
        $work_page = get_page_by_path('work');
    }

    if ($work_page instanceof \WP_Post) {
        $permalink = get_permalink($work_page);
        if ($permalink !== false) {
            $target_url = $permalink;
        }
    }

    wp_safe_redirect($target_url, 301, 'KK Aurora');
    exit;
}
add_action('template_redirect', __NAMESPACE__ . '\\redirect_legacy_projects_path', 1);

/**
 * Keep single-post related cards from repeating the article being read and
 * prefer same-category posts when they exist.
 *
 * @param array<string, mixed> $query Query args generated by the Query Loop block.
 * @return array<string, mixed>
 */
function exclude_current_post_from_related_query(array $query, \WP_Block $block): array {
    if (!is_singular('post')) {
        return $query;
    }

    $class_name = (string) ($block->parsed_block['attrs']['className'] ?? '');
    $query_id = isset($block->context['queryId']) ? (int) $block->context['queryId'] : 0;
    if (!str_contains($class_name, 'aurora-related-query') && $query_id !== 3) {
        return $query;
    }

    $current_post_id = get_queried_object_id();
    if ($current_post_id <= 0) {
        return $query;
    }

    $excluded = isset($query['post__not_in']) && is_array($query['post__not_in'])
        ? $query['post__not_in']
        : [];
    $excluded[] = $current_post_id;

    $query['post__not_in'] = array_values(array_unique(array_map('absint', $excluded)));

    $category_ids = wp_get_post_categories($current_post_id);
    if ($category_ids === []) {
        return $query;
    }

    $has_same_category = get_posts([
        'category__in'        => $category_ids,
        'fields'              => 'ids',
        'ignore_sticky_posts' => true,
        'no_found_rows'       => true,
        'post__not_in'        => [$current_post_id],
        'post_status'         => 'publish',
        'posts_per_page'      => 1,
    ]);

    if ($has_same_category !== []) {
        $query['category__in'] = $category_ids;
    }

    return $query;
}
add_filter('query_loop_block_query_vars', __NAMESPACE__ . '\\exclude_current_post_from_related_query', 10, 2);

function public_site_name(): string {
    return 'Kris Krüg';
}

function homepage_meta_description(): string {
    return 'Kris Krüg is a Vancouver AI keynote speaker, creative technologist, and community builder leading BC + AI and curating Futureproof Festival.';
}

function filter_feed_bloginfo(string $value, string $show): string {
    if ($show === 'name') {
        return public_site_name();
    }

    if ($show === 'description') {
        return homepage_meta_description();
    }

    return $value;
}
add_filter('get_bloginfo_rss', __NAMESPACE__ . '\\filter_feed_bloginfo', 10, 2);

function filter_feed_title(string $title): string {
    if (is_home()) {
        return public_site_name();
    }

    $stored_site_name = get_option('blogname', '');
    if (!is_string($stored_site_name) || trim($stored_site_name) === '') {
        return $title;
    }

    $decoded_title = html_entity_decode($title, ENT_QUOTES | ENT_HTML5, 'UTF-8');
    $decoded_site_name = html_entity_decode($stored_site_name, ENT_QUOTES | ENT_HTML5, 'UTF-8');

    return str_replace($decoded_site_name, public_site_name(), $decoded_title);
}
add_filter('get_wp_title_rss', __NAMESPACE__ . '\\filter_feed_title');

/**
 * Resolve the standard search description from the site's existing SEO fields.
 */
function public_meta_description(): string {
    $description = '';

    if (is_front_page()) {
        $description = get_option('advanced_seo_front_page_description', '');
        if (!is_string($description) || trim($description) === '') {
            $description = homepage_meta_description();
        }
    } elseif (is_home()) {
        $description = writing_archive_meta_description();
    } elseif (is_singular()) {
        $post = get_queried_object();
        if ($post instanceof \WP_Post) {
            $description = get_post_meta($post->ID, 'advanced_seo_description', true);
            if (!is_string($description) || trim($description) === '') {
                $description = get_the_excerpt($post);
            }
            if ($description === '') {
                $description = wp_trim_words(wp_strip_all_tags($post->post_content), 40);
            }
        }
    } elseif (is_category() || is_tag() || is_tax()) {
        $description = term_description();
    }

    if (!is_string($description) || trim($description) === '') {
        return '';
    }

    return mb_substr(wp_strip_all_tags($description), 0, 300);
}

/**
 * Resolve the clean URL for the current page of the Writing archive.
 */
function writing_archive_canonical_url(): string {
    if (!is_home() || is_front_page()) {
        return '';
    }

    $paged = max(1, (int) get_query_var('paged'));
    $page_url = get_pagenum_link($paged, false);
    $path = wp_parse_url($page_url, PHP_URL_PATH);

    if (!is_string($path) || $path === '') {
        return '';
    }

    return home_url($path);
}

/**
 * Resolve the canonical URL for archive and search routes from the query, not
 * the request path: non-canonical paths such as a wrong category parent, a
 * mixed-case slug or an unpadded month still return 200 without a redirect.
 */
function archive_canonical_url(): string {
    $url = '';

    if (is_search()) {
        $query = get_query_var('s');
        if (is_string($query) && trim($query) !== '') {
            $url = get_search_link($query);
        }
    } elseif (is_category() || is_tag() || is_tax()) {
        $url = get_term_link(get_queried_object());
    } elseif (is_author()) {
        $url = get_author_posts_url(get_queried_object_id());
    } elseif (is_post_type_archive()) {
        $post_type = get_query_var('post_type');
        $url = get_post_type_archive_link(is_array($post_type) ? (string) reset($post_type) : (string) $post_type);
    } elseif (is_day()) {
        $url = get_day_link(get_query_var('year'), get_query_var('monthnum'), get_query_var('day'));
    } elseif (is_month()) {
        $url = get_month_link(get_query_var('year'), get_query_var('monthnum'));
    } elseif (is_year()) {
        $url = get_year_link(get_query_var('year'));
    }

    if (!is_string($url) || $url === '') {
        return home_url('/');
    }

    $paged = (int) get_query_var('paged');
    if ($paged < 2) {
        return $url;
    }

    global $wp_rewrite;

    return user_trailingslashit(trailingslashit($url) . $wp_rewrite->pagination_base . '/' . $paged, 'paged');
}

/**
 * Give the posts archive the canonical that WordPress core omits.
 */
function render_writing_archive_canonical(): void {
    $canonical = writing_archive_canonical_url();
    if ($canonical === '') {
        return;
    }

    printf('<link rel="canonical" href="%s" />' . "\n", esc_url($canonical));
}
add_action('wp_head', __NAMESPACE__ . '\\render_writing_archive_canonical', 4);

/**
 * Build the site's canonical search, Open Graph, and Twitter Card values.
 *
 * @return array<string, string>
 */
function social_meta_tags(): array {
    $description = public_meta_description();

    $tags = [
        'og:site_name'   => public_site_name(),
        'og:title'       => wp_get_document_title(),
        'og:type'        => 'website',
        'og:url'         => home_url('/'),
        'og:description' => $description !== '' ? $description : fallback_social_description(),
        'twitter:site'   => '@kriskrug',
    ];

    if ($description !== '') {
        $tags['description'] = $description;
    }

    if (is_singular()) {
        $post = get_queried_object();
        if ($post instanceof \WP_Post) {
            $singular_title = get_the_title($post);
            if (trim(wp_strip_all_tags($singular_title)) !== '') {
                $tags['og:title'] = $singular_title;
            }
            $tags['og:type'] = is_singular('post') ? 'article' : 'website';
            $tags['og:url'] = get_permalink($post);

            $image = get_the_post_thumbnail_url($post, 'large');
            if (!$image && preg_match('/<img[^>]+src=["\']([^"\']+)/i', $post->post_content, $match)) {
                $image = $match[1];
            }
            if ($image) {
                $tags['og:image'] = $image;
                $tags['og:image:secure_url'] = $image;
            }
        }
    } elseif (is_archive() || is_search()) {
        $tags['og:url'] = archive_canonical_url();
    }

    if (empty($tags['og:image']) && has_site_icon()) {
        $tags['og:image'] = get_site_icon_url(512);
        $tags['og:image:secure_url'] = $tags['og:image'];
    }

    return $tags;
}

/**
 * Print social metadata when the temporary production snippet is not active.
 */
function render_social_meta_tags(): void {
    if (defined('KK_OG_SNIPPET_ACTIVE') || is_feed()) {
        return;
    }

    $tags = social_meta_tags();
    $tags = work_page_open_graph_fallback($tags);
    $tags = writing_archive_open_graph_fallback($tags);
    $tags = twitter_card_tag_fallbacks($tags);
    $tags['og:description'] = mb_substr(wp_strip_all_tags((string) ($tags['og:description'] ?? '')), 0, 300);

    foreach ($tags as $name => $value) {
        if (!is_scalar($value) || $value === '') {
            continue;
        }
        $attribute = $name === 'description' || str_starts_with($name, 'twitter:') ? 'name' : 'property';
        printf(
            '<meta %s="%s" content="%s" />' . "\n",
            esc_attr($attribute),
            esc_attr($name),
            esc_attr((string) $value)
        );
    }
}
add_action('wp_head', __NAMESPACE__ . '\\render_social_meta_tags', 5);

/**
 * Set a real social fallback image on Work when the default image is unsuitable.
 *
 * @param array<string, string> $tags Existing Open Graph tags.
 * @return array<string, string>
 */
function work_page_open_graph_fallback(array $tags): array {
    if (!is_page(['recent-projects-include', 'work'])) {
        return $tags;
    }

    $image = get_theme_file_uri('assets/img/bcai-living-ecosystem.jpg');

    $tags['og:image'] = $image;
    $tags['og:image:secure_url'] = $image;
    $tags['og:image:width'] = '1200';
    $tags['og:image:height'] = '800';
    $tags['og:image:alt'] = 'BC + AI ecosystem graphic showing community programs and events';
    $tags['twitter:image'] = $image;
    $tags['twitter:image:alt'] = 'BC + AI ecosystem graphic showing community programs and events';

    return $tags;
}

function writing_archive_meta_description(): string {
    $fallback = 'Read Kris Krüg field notes on responsible AI, creative technology, community building, Indigenous tech, media, culture, practical workflows, and events.';
    $posts_page_id = (int) get_option('page_for_posts');
    if ($posts_page_id <= 0) {
        return $fallback;
    }

    $description = get_post_meta($posts_page_id, 'advanced_seo_description', true);
    if (!is_string($description) || trim($description) === '') {
        return $fallback;
    }

    return wp_strip_all_tags($description);
}

/**
 * Share-card description for routes without their own, so the retired site
 * tagline never reaches a card. Non-journal routes take the theme's hard-coded
 * homepage text (the RSS description), not the live front-page SEO option.
 */
function fallback_social_description(): string {
    return is_journal() ? writing_archive_meta_description() : homepage_meta_description();
}

function suppress_jetpack_meta_description(array $tags): array {
    if (defined('KK_OG_SNIPPET_ACTIVE')) {
        return $tags;
    }

    unset($tags['description']);

    return $tags;
}
add_filter('jetpack_seo_meta_tags', __NAMESPACE__ . '\\suppress_jetpack_meta_description', PHP_INT_MAX);

/**
 * Set archive-specific social metadata for the Writing landing page.
 *
 * @param array<string, string> $tags Existing Open Graph tags.
 * @return array<string, string>
 */
function writing_archive_open_graph_fallback(array $tags): array {
    if (!is_home() || is_front_page()) {
        return $tags;
    }

    $image = 'https://i0.wp.com/kriskrug.co/wp-content/uploads/2026/02/06-mycelial-action-network.png?fit=1200%2C686&ssl=1';
    $description = writing_archive_meta_description();
    $canonical = writing_archive_canonical_url();

    $tags['og:title'] = 'Writing | Kris Krüg';
    if ($canonical !== '') {
        $tags['og:url'] = $canonical;
    }
    $tags['og:description'] = $description;
    $tags['og:image'] = $image;
    $tags['og:image:secure_url'] = $image;
    $tags['og:image:width'] = '1200';
    $tags['og:image:height'] = '686';
    $tags['og:image:alt'] = 'Mycelial network artwork representing connected AI-era field notes';
    $tags['twitter:card'] = 'summary_large_image';
    $tags['twitter:title'] = 'Writing | Kris Krüg';
    $tags['twitter:description'] = $description;
    $tags['twitter:image'] = $image;
    $tags['twitter:image:alt'] = 'Mycelial network artwork representing connected AI-era field notes';

    return $tags;
}

/**
 * Mirror available Open Graph metadata into missing Twitter Card fields.
 *
 * @param array<string, string> $tags Existing Open Graph/Twitter tags.
 * @return array<string, string>
 */
function twitter_card_tag_fallbacks(array $tags): array {
    if (empty($tags['twitter:site'])) {
        $tags['twitter:site'] = '@kriskrug';
    }

    if (empty($tags['twitter:title'])) {
        $title = '';
        if (!empty($tags['og:title']) && is_string($tags['og:title'])) {
            $title = $tags['og:title'];
        } else {
            $title = wp_get_document_title();
        }

        if ($title !== '') {
            $tags['twitter:title'] = wp_strip_all_tags($title);
        }
    }

    if (empty($tags['twitter:description'])) {
        $description = '';
        if (!empty($tags['og:description']) && is_string($tags['og:description'])) {
            $description = $tags['og:description'];
        } elseif (!empty($tags['description']) && is_string($tags['description'])) {
            $description = $tags['description'];
        } elseif (is_singular()) {
            $description = get_the_excerpt();
        }

        if ($description !== '') {
            $tags['twitter:description'] = wp_strip_all_tags($description);
        }
    }

    if (empty($tags['twitter:image']) && !empty($tags['og:image']) && is_string($tags['og:image'])) {
        $tags['twitter:image'] = $tags['og:image'];
    }

    if (empty($tags['twitter:image:alt']) && !empty($tags['og:image:alt']) && is_string($tags['og:image:alt'])) {
        $tags['twitter:image:alt'] = $tags['og:image:alt'];
    }

    if (empty($tags['twitter:card'])) {
        $tags['twitter:card'] = empty($tags['twitter:image']) ? 'summary' : 'summary_large_image';
    }

    return $tags;
}

/**
 * Expose high-signal category feeds to feed readers on the Writing archive.
 */
function writing_archive_category_feed_discovery(): void {
    if (!is_home() || is_front_page()) {
        return;
    }

    $categories = get_categories([
        'hide_empty' => true,
        'number'     => 8,
        'orderby'    => 'count',
        'order'      => 'DESC',
    ]);

    foreach ($categories as $category) {
        $feed_url = get_category_feed_link((int) $category->term_id);
        if (!$feed_url) {
            continue;
        }

        printf(
            "<link rel=\"alternate\" type=\"application/rss+xml\" title=\"%s\" href=\"%s\" />\n",
            esc_attr(sprintf('%s category feed - Kris Krüg', wp_strip_all_tags($category->name))),
            esc_url($feed_url)
        );
    }
}
add_action('wp_head', __NAMESPACE__ . '\\writing_archive_category_feed_discovery', 12);

<?php
/**
 * Approved singular search-title handling.
 *
 * @package KK_Aurora
 */

declare(strict_types=1);

namespace KK_Aurora;

if (!defined('ABSPATH')) {
    exit;
}

/**
 * Normalize an approved search title stored in post meta.
 */
function approved_document_title(mixed $value): string {
    if (!is_string($value)) {
        return '';
    }

    return trim(wp_strip_all_tags($value));
}

/**
 * Whether the request is the first page of the static posts page (Writing).
 *
 * WordPress treats the page assigned as page_for_posts as an archive, so it is
 * not singular, but its queried object is still that page.
 */
function is_first_posts_page(): bool {
    return is_home() && !is_front_page() && !is_paged();
}

/**
 * Use the approved per-item search title without changing the public post title.
 */
function filter_pre_get_document_title(string $title): string {
    if (!is_singular() && !is_first_posts_page()) {
        return $title;
    }

    $post = get_queried_object();
    if (!$post instanceof \WP_Post) {
        return $title;
    }

    $approved_title = approved_document_title(
        get_post_meta($post->ID, 'jetpack_seo_html_title', true)
    );

    return $approved_title !== '' ? $approved_title : $title;
}
add_filter(
    'pre_get_document_title',
    __NAMESPACE__ . '\\filter_pre_get_document_title',
    PHP_INT_MAX
);

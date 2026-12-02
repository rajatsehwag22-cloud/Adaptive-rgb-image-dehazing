#include <stdint.h>

// One HLS IP is invoked twice per image:
//   mode 0: RGB -> atmospheric map + raw transmission
//   mode 1: RGB + atmospheric map + refined transmission -> E3-E image
// RGB buffers are row-major HWC float32 (R,G,B) to match the Python reference.
extern "C" void e51_pixel_core(
    const float *rgb,
    float *atmospheric_map,
    float *transmission,
    float *output,
    uint32_t width,
    uint32_t height,
    uint32_t mode,
    float a_far_r,
    float a_far_g,
    float a_far_b,
    float a_near_r,
    float a_near_g,
    float a_near_b,
    float i_max,
    float omega,
    float t_min,
    float chroma_strength) {
#pragma HLS INTERFACE m_axi port=rgb bundle=gmem offset=slave max_read_burst_length=64 max_write_burst_length=64
#pragma HLS INTERFACE m_axi port=atmospheric_map bundle=gmem offset=slave max_read_burst_length=64 max_write_burst_length=64
#pragma HLS INTERFACE m_axi port=transmission bundle=gmem offset=slave max_read_burst_length=64 max_write_burst_length=64
#pragma HLS INTERFACE m_axi port=output bundle=gmem offset=slave max_read_burst_length=64 max_write_burst_length=64

#pragma HLS INTERFACE s_axilite port=rgb bundle=control
#pragma HLS INTERFACE s_axilite port=atmospheric_map bundle=control
#pragma HLS INTERFACE s_axilite port=transmission bundle=control
#pragma HLS INTERFACE s_axilite port=output bundle=control
#pragma HLS INTERFACE s_axilite port=width bundle=control
#pragma HLS INTERFACE s_axilite port=height bundle=control
#pragma HLS INTERFACE s_axilite port=mode bundle=control
#pragma HLS INTERFACE s_axilite port=a_far_r bundle=control
#pragma HLS INTERFACE s_axilite port=a_far_g bundle=control
#pragma HLS INTERFACE s_axilite port=a_far_b bundle=control
#pragma HLS INTERFACE s_axilite port=a_near_r bundle=control
#pragma HLS INTERFACE s_axilite port=a_near_g bundle=control
#pragma HLS INTERFACE s_axilite port=a_near_b bundle=control
#pragma HLS INTERFACE s_axilite port=i_max bundle=control
#pragma HLS INTERFACE s_axilite port=omega bundle=control
#pragma HLS INTERFACE s_axilite port=t_min bundle=control
#pragma HLS INTERFACE s_axilite port=chroma_strength bundle=control
#pragma HLS INTERFACE s_axilite port=return bundle=control

    const uint32_t pixel_count = width * height;
    const float weight_r = 0.299f;
    const float weight_g = 0.587f;
    const float weight_b = 0.114f;

    if (mode == 0) {
        for (uint32_t p = 0; p < pixel_count; ++p) {
#pragma HLS PIPELINE II=1
            const float r = rgb[3 * p + 0];
            const float g = rgb[3 * p + 1];
            const float b = rgb[3 * p + 2];
            const float gray = weight_r * r + weight_g * g + weight_b * b;

            float air_r;
            float air_g;
            float air_b;
            if (i_max <= 1.0e-8f) {
                air_r = a_far_r;
                air_g = a_far_g;
                air_b = a_far_b;
            } else if (gray >= i_max) {
                air_r = a_far_r;
                air_g = a_far_g;
                air_b = a_far_b;
            } else {
                float eta = (i_max - gray) / i_max;
                eta = eta < 0.0f ? 0.0f : (eta > 1.0f ? 1.0f : eta);
                const float near_weight = eta;
                const float far_weight = 1.0f - eta;
                air_r = far_weight * a_far_r + near_weight * a_near_r;
                air_g = far_weight * a_far_g + near_weight * a_near_g;
                air_b = far_weight * a_far_b + near_weight * a_near_b;
            }

            atmospheric_map[3 * p + 0] = air_r;
            atmospheric_map[3 * p + 1] = air_g;
            atmospheric_map[3 * p + 2] = air_b;

            float min_ratio = 3.402823466e+38f;
            if (air_r > 1.0e-8f) {
                const float q = r / air_r;
                min_ratio = q < min_ratio ? q : min_ratio;
            } else {
                min_ratio = 0.0f;
            }
            if (air_g > 1.0e-8f) {
                const float q = g / air_g;
                min_ratio = q < min_ratio ? q : min_ratio;
            } else {
                min_ratio = 0.0f;
            }
            if (air_b > 1.0e-8f) {
                const float q = b / air_b;
                min_ratio = q < min_ratio ? q : min_ratio;
            } else {
                min_ratio = 0.0f;
            }

            float c_min = r < g ? r : g;
            c_min = c_min < b ? c_min : b;
            float c_max = r > g ? r : g;
            c_max = c_max > b ? c_max : b;
            const float denom = c_min + c_max;
            float ratio = denom > 1.0e-8f ? c_min / denom : 0.0f;
            ratio = ratio < 0.0f ? 0.0f : (ratio > 1.0f ? 1.0f : ratio);
            // E3-E/E5.1 use gamma=2.0; keep this square explicit so HLS
            // does not synthesize a general-purpose floating-point pow unit.
            const float ratio_power = ratio * ratio;
            const float correction = 1.0f - ratio_power;
            float t = 1.0f - omega * min_ratio * correction;
            t = t < 0.0f ? 0.0f : (t > 1.0f ? 1.0f : t);
            transmission[p] = t;
        }
    } else if (mode == 1) {
        for (uint32_t p = 0; p < pixel_count; ++p) {
#pragma HLS PIPELINE II=1
            const float r = rgb[3 * p + 0];
            const float g = rgb[3 * p + 1];
            const float b = rgb[3 * p + 2];
            const float t_in = transmission[p];
            const float t = t_in > t_min ? t_in : t_min;

            const float j_r_raw = (r - atmospheric_map[3 * p + 0]) / t
                                + atmospheric_map[3 * p + 0];
            const float j_g_raw = (g - atmospheric_map[3 * p + 1]) / t
                                + atmospheric_map[3 * p + 1];
            const float j_b_raw = (b - atmospheric_map[3 * p + 2]) / t
                                + atmospheric_map[3 * p + 2];
            const float j_r = j_r_raw < 0.0f ? 0.0f : (j_r_raw > 1.0f ? 1.0f : j_r_raw);
            const float j_g = j_g_raw < 0.0f ? 0.0f : (j_g_raw > 1.0f ? 1.0f : j_g_raw);
            const float j_b = j_b_raw < 0.0f ? 0.0f : (j_b_raw > 1.0f ? 1.0f : j_b_raw);

            const float y_src = weight_r * r + weight_g * g + weight_b * b;
            const float y_out = weight_r * j_r + weight_g * j_g + weight_b * j_b;
            const float c_r = (1.0f - chroma_strength) * (j_r - y_out)
                            + chroma_strength * (r - y_src);
            const float c_g = (1.0f - chroma_strength) * (j_g - y_out)
                            + chroma_strength * (g - y_src);
            const float c_b = (1.0f - chroma_strength) * (j_b - y_out)
                            + chroma_strength * (b - y_src);

            const float out_r = y_out + c_r;
            const float out_g = y_out + c_g;
            const float out_b = y_out + c_b;
            output[3 * p + 0] = out_r < 0.0f ? 0.0f : (out_r > 1.0f ? 1.0f : out_r);
            output[3 * p + 1] = out_g < 0.0f ? 0.0f : (out_g > 1.0f ? 1.0f : out_g);
            output[3 * p + 2] = out_b < 0.0f ? 0.0f : (out_b > 1.0f ? 1.0f : out_b);
        }
    }
}
